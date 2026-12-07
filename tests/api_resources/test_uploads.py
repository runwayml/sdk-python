# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import io
import os
from typing import Any
from pathlib import Path
from typing_extensions import override

import httpx
import respx
import pytest
from respx import MockRouter

from runwayml import RunwayML, AsyncRunwayML, APIStatusError, APITimeoutError, APIConnectionError
from runwayml.resources.uploads import _UploadRetries

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")
sample_file = Path(__file__).parent.parent / "sample_file.txt"
_ORIGINAL_DELAY = _UploadRetries.delay


class TestUploads:
    @pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])
    @pytest.mark.parametrize(
        "file",
        [
            b"raw bytes content",
            io.BytesIO(b"content"),
            (None, b"content"),
        ],
        ids=["raw_bytes", "bytesio_no_name", "tuple_none_filename"],
    )
    def test_create_ephemeral_rejects_invalid_files(self, client: RunwayML, file: Any) -> None:
        """Files without inferrable filename should be rejected with clear error."""
        with pytest.raises(ValueError, match="Cannot infer filename from file"):
            client.uploads.create_ephemeral(file=file)

    @pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])
    @pytest.mark.respx
    @pytest.mark.parametrize(
        "file_type",
        ["path", "tuple", "file_object"],
        ids=["path", "tuple_with_filename", "file_object_with_name"],
    )
    def test_create_ephemeral_accepts_valid_files(
        self, respx_mock: MockRouter, client: RunwayML, file_type: str
    ) -> None:
        """Files with inferrable filename should be accepted."""
        if file_type == "path":
            file: Any = sample_file
        elif file_type == "tuple":
            file = ("test.txt", b"content")
        else:  # file_object
            file = open(sample_file, "rb")

        respx_mock.post(f"{base_url}/v1/uploads").mock(
            return_value=httpx.Response(
                200,
                json={
                    "runwayUri": "runway://upload/test123",
                    "uploadUrl": "https://storage.example.com/upload",
                    "fields": {"key": "value"},
                },
            )
        )
        respx_mock.post("https://storage.example.com/upload").mock(return_value=httpx.Response(204))

        try:
            response = client.uploads.create_ephemeral(file=file)
            assert response.uri == "runway://upload/test123"
        finally:
            if file_type == "file_object":
                file.close()


class TestAsyncUploads:
    @pytest.mark.parametrize("async_client", [False, True], indirect=True, ids=["loose", "strict"])
    @pytest.mark.parametrize(
        "file",
        [
            b"raw bytes content",
            io.BytesIO(b"content"),
            (None, b"content"),
        ],
        ids=["raw_bytes", "bytesio_no_name", "tuple_none_filename"],
    )
    async def test_create_ephemeral_rejects_invalid_files(self, async_client: AsyncRunwayML, file: Any) -> None:
        """Files without inferrable filename should be rejected with clear error."""
        with pytest.raises(ValueError, match="Cannot infer filename from file"):
            await async_client.uploads.create_ephemeral(file=file)

    @pytest.mark.parametrize("async_client", [False, True], indirect=True, ids=["loose", "strict"])
    @pytest.mark.respx
    @pytest.mark.parametrize(
        "file_type",
        ["path", "tuple", "file_object"],
        ids=["path", "tuple_with_filename", "file_object_with_name"],
    )
    async def test_create_ephemeral_accepts_valid_files(
        self, respx_mock: MockRouter, async_client: AsyncRunwayML, file_type: str
    ) -> None:
        """Files with inferrable filename should be accepted."""
        if file_type == "path":
            file: Any = sample_file
        elif file_type == "tuple":
            file = ("test.txt", b"content")
        else:  # file_object
            file = open(sample_file, "rb")

        respx_mock.post(f"{base_url}/v1/uploads").mock(
            return_value=httpx.Response(
                200,
                json={
                    "runwayUri": "runway://upload/test123",
                    "uploadUrl": "https://storage.example.com/upload",
                    "fields": {"key": "value"},
                },
            )
        )
        respx_mock.post("https://storage.example.com/upload").mock(return_value=httpx.Response(204))

        try:
            response = await async_client.uploads.create_ephemeral(file=file)
            assert response.uri == "runway://upload/test123"
        finally:
            if file_type == "file_object":
                file.close()


storage_url = "https://storage.example.com/upload"


def _mock_upload(
    respx_mock: MockRouter, storage_results: list[httpx.Response | Exception]
) -> tuple[respx.Route, list[bytes]]:
    """Serve /v1/uploads normally and answer each storage attempt with the next entry of `storage_results`.

    Returns the /v1/uploads route and the body of every storage attempt, in order.
    """
    placeholder = respx_mock.post(f"{base_url}/v1/uploads").mock(
        return_value=httpx.Response(
            200,
            json={"runwayUri": "runway://upload/retry", "uploadUrl": storage_url, "fields": {"key": "value"}},
        )
    )
    bodies: list[bytes] = []

    def respond(request: httpx.Request) -> httpx.Response:
        bodies.append(request.read())
        result = storage_results[len(bodies) - 1]
        if isinstance(result, Exception):
            raise result
        return result

    respx_mock.post(storage_url).mock(side_effect=respond)
    return placeholder, bodies


def _zero_delay(*_args: object) -> float:
    return 0


@pytest.fixture(autouse=True)
def no_retry_sleep(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_UploadRetries, "delay", _zero_delay)


class TestUploadRetries:
    @pytest.mark.respx
    def test_retries_a_dropped_connection(self, respx_mock: MockRouter, client: RunwayML) -> None:
        placeholder, bodies = _mock_upload(
            respx_mock, [httpx.RemoteProtocolError("Server disconnected"), httpx.Response(204)]
        )

        response = client.uploads.create_ephemeral(file=("test.txt", b"content"))

        assert response.uri == "runway://upload/retry"
        assert len(bodies) == 2
        # Retries reuse the pre-signed POST instead of requesting a new one.
        assert placeholder.call_count == 1

    @pytest.mark.respx
    def test_retries_a_retryable_status(self, respx_mock: MockRouter, client: RunwayML) -> None:
        _, bodies = _mock_upload(respx_mock, [httpx.Response(503, text="Slow Down"), httpx.Response(204)])

        response = client.uploads.create_ephemeral(file=("test.txt", b"content"))

        assert response.uri == "runway://upload/retry"
        assert len(bodies) == 2

    @pytest.mark.respx
    def test_does_not_retry_403(self, respx_mock: MockRouter, client: RunwayML) -> None:
        _, bodies = _mock_upload(respx_mock, [httpx.Response(403, text="AccessDenied")])

        with pytest.raises(APIStatusError) as exc_info:
            client.uploads.create_ephemeral(file=("test.txt", b"content"))

        assert exc_info.value.status_code == 403
        assert len(bodies) == 1

    @pytest.mark.respx
    def test_respects_max_retries_zero(self, respx_mock: MockRouter, client: RunwayML) -> None:
        _, bodies = _mock_upload(respx_mock, [httpx.ConnectError("refused")])

        with pytest.raises(APIConnectionError):
            client.with_options(max_retries=0).uploads.create_ephemeral(file=("test.txt", b"content"))

        assert len(bodies) == 1

    @pytest.mark.respx
    def test_gives_up_with_sdk_connection_error(self, respx_mock: MockRouter, client: RunwayML) -> None:
        # Before this change, the raw httpx error escaped instead of APIConnectionError.
        _, bodies = _mock_upload(respx_mock, [httpx.ReadError("other side closed")] * 3)

        with pytest.raises(APIConnectionError) as exc_info:
            client.with_options(max_retries=2).uploads.create_ephemeral(file=("test.txt", b"content"))

        assert not isinstance(exc_info.value, APITimeoutError)
        assert isinstance(exc_info.value.__cause__, httpx.ReadError)
        assert len(bodies) == 3

    @pytest.mark.respx
    def test_raises_sdk_timeout_error(self, respx_mock: MockRouter, client: RunwayML) -> None:
        _mock_upload(respx_mock, [httpx.WriteTimeout("timed out")] * 3)

        with pytest.raises(APITimeoutError):
            client.uploads.create_ephemeral(file=("test.txt", b"content"))

    @pytest.mark.respx
    def test_rewinds_file_object_before_retrying(self, respx_mock: MockRouter, client: RunwayML) -> None:
        _, bodies = _mock_upload(respx_mock, [httpx.ReadError("other side closed"), httpx.Response(204)])

        with open(sample_file, "rb") as f:
            client.uploads.create_ephemeral(file=f)

        assert len(bodies) == 2
        assert sample_file.read_bytes() in bodies[1]

    @pytest.mark.respx
    def test_does_not_retry_unrewindable_stream(self, respx_mock: MockRouter, client: RunwayML) -> None:
        class OneShotStream(io.BytesIO):
            @override
            def seekable(self) -> bool:
                return False

        _, bodies = _mock_upload(respx_mock, [httpx.ReadError("other side closed"), httpx.Response(204)])

        with pytest.raises(APIConnectionError):
            client.uploads.create_ephemeral(file=("test.txt", OneShotStream(b"content")))

        assert len(bodies) == 1


class TestAsyncUploadRetries:
    @pytest.mark.respx
    async def test_retries_a_dropped_connection(self, respx_mock: MockRouter, async_client: AsyncRunwayML) -> None:
        placeholder, bodies = _mock_upload(
            respx_mock, [httpx.RemoteProtocolError("Server disconnected"), httpx.Response(204)]
        )

        response = await async_client.uploads.create_ephemeral(file=("test.txt", b"content"))

        assert response.uri == "runway://upload/retry"
        assert len(bodies) == 2
        assert placeholder.call_count == 1

    @pytest.mark.respx
    async def test_gives_up_with_sdk_connection_error(
        self, respx_mock: MockRouter, async_client: AsyncRunwayML
    ) -> None:
        _, bodies = _mock_upload(respx_mock, [httpx.ReadError("other side closed")] * 3)

        with pytest.raises(APIConnectionError):
            await async_client.with_options(max_retries=2).uploads.create_ephemeral(file=("test.txt", b"content"))

        assert len(bodies) == 3

    @pytest.mark.respx
    async def test_rewinds_file_object_before_retrying(
        self, respx_mock: MockRouter, async_client: AsyncRunwayML
    ) -> None:
        _, bodies = _mock_upload(respx_mock, [httpx.ReadError("other side closed"), httpx.Response(204)])

        with open(sample_file, "rb") as f:
            await async_client.uploads.create_ephemeral(file=f)

        assert len(bodies) == 2
        assert sample_file.read_bytes() in bodies[1]


def test_retry_delay_honors_retry_after(client: RunwayML) -> None:
    retries = _UploadRetries.__new__(_UploadRetries)
    retries._client = client
    error = APIStatusError(
        "Upload failed with status 429",
        response=httpx.Response(429, headers={"retry-after": "3"}, request=httpx.Request("POST", storage_url)),
        body=None,
    )
    # The autouse fixture stubs `delay`, so call the original implementation.
    assert _ORIGINAL_DELAY(retries, 0, error) == 3
