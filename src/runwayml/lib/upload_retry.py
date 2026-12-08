"""Retries for the storage upload in `uploads.create_ephemeral()`.

The upload to the pre-signed storage URL is a direct httpx request, so it doesn't
go through the client's own retry logic or error conversion. This module adds both.
It lives in `lib/` so that SDK regeneration never overwrites it.
"""

from __future__ import annotations

import time
import random
from typing import IO, TYPE_CHECKING, Any, Callable, Awaitable

import anyio
import httpx

from .._types import HttpxFileTypes
from .._constants import MAX_RETRY_DELAY, INITIAL_RETRY_DELAY
from .._exceptions import APIError, APIStatusError, APITimeoutError, APIConnectionError

if TYPE_CHECKING:
    from .._base_client import BaseClient

__all__ = ["upload_with_retries", "async_upload_with_retries"]


def _raise_for_upload_status(response: httpx.Response) -> None:
    """Raise APIStatusError if the storage upload returned an error status."""
    if response.is_error:
        raise APIStatusError(
            message=f"Upload failed with status {response.status_code}",
            response=response,
            body=response.text,
        )


def _to_connection_error(err: httpx.RequestError, upload_url: str) -> APIConnectionError:
    """Convert an httpx request error (raised by `post()` itself) into the SDK's error types."""
    try:
        request = err.request
    except RuntimeError:  # httpx raises this when the error has no request attached
        request = httpx.Request("POST", httpx.URL(upload_url))
    if isinstance(err, httpx.TimeoutException):
        return APITimeoutError(request=request)
    return APIConnectionError(message=str(err) or "Connection error.", request=request)


class UploadRetries:
    """Decides whether and when to retry the storage upload.

    Follows the client's rules for API requests: connection errors, timeouts and
    retryable statuses (408, 409, 429, 5xx, or `x-should-retry`) are retried up to
    `max_retries` times, with exponential backoff that honors `Retry-After`.
    The pre-signed POST stays valid until its policy expires, so retries reuse it.
    """

    def __init__(self, client: BaseClient[Any, Any], file_tuple: HttpxFileTypes) -> None:
        self._client = client
        self._stream: IO[bytes] | None = None
        self._start = 0
        self._can_resend = True
        content = file_tuple[1] if isinstance(file_tuple, tuple) else file_tuple
        if not isinstance(content, (bytes, bytearray)):
            # A file object is consumed by each attempt: rewind it before re-sending,
            # and don't retry if it can't be rewound.
            seekable = getattr(content, "seekable", None)
            if callable(seekable) and seekable():
                self._stream = content
                self._start = self._stream.tell()
            else:
                self._can_resend = False

    def should_retry(self, retries_taken: int, error: APIError) -> bool:
        if not self._can_resend or retries_taken >= self._client.max_retries:
            return False
        if isinstance(error, APIStatusError):
            return self._client._should_retry(error.response)
        return isinstance(error, APIConnectionError)

    def delay(self, retries_taken: int, error: APIError) -> float:
        if isinstance(error, APIStatusError):
            retry_after = self._client._parse_retry_after_header(error.response.headers)
            if retry_after is not None and 0 < retry_after <= 60:
                return retry_after
        sleep_seconds = min(INITIAL_RETRY_DELAY * pow(2.0, min(retries_taken, 1000)), MAX_RETRY_DELAY)
        return sleep_seconds * (1 - 0.25 * random.random())

    def rewind(self) -> None:
        if self._stream is not None:
            self._stream.seek(self._start)


def upload_with_retries(
    client: BaseClient[Any, Any],
    upload_url: str,
    file_tuple: HttpxFileTypes,
    send: Callable[[], httpx.Response],
) -> None:
    """Call `send()` to upload the file, retrying it and raising SDK errors on failure."""
    retries = UploadRetries(client, file_tuple)
    retries_taken = 0
    while True:
        try:
            try:
                response = send()
            except httpx.RequestError as err:
                raise _to_connection_error(err, upload_url) from err
            _raise_for_upload_status(response)
            return
        except (APIConnectionError, APIStatusError) as err:
            if not retries.should_retry(retries_taken, err):
                raise
            time.sleep(retries.delay(retries_taken, err))
            retries.rewind()
            retries_taken += 1


async def async_upload_with_retries(
    client: BaseClient[Any, Any],
    upload_url: str,
    file_tuple: HttpxFileTypes,
    send: Callable[[], Awaitable[httpx.Response]],
) -> None:
    """Async version of `upload_with_retries()`."""
    retries = UploadRetries(client, file_tuple)
    retries_taken = 0
    while True:
        try:
            try:
                response = await send()
            except httpx.RequestError as err:
                raise _to_connection_error(err, upload_url) from err
            _raise_for_upload_status(response)
            return
        except (APIConnectionError, APIStatusError) as err:
            if not retries.should_retry(retries_taken, err):
                raise
            await anyio.sleep(retries.delay(retries_taken, err))
            retries.rewind()
            retries_taken += 1
