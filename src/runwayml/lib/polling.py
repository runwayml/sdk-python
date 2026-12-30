import time
import types
import random
from typing import TYPE_CHECKING, Any, Type, Union, TypeVar, Callable, Annotated, Coroutine, cast
from typing_extensions import ParamSpec, TypeAlias

import anyio
from pydantic import PrivateAttr

from runwayml._utils import PropertyInfo

from .._compat import PYDANTIC_V1
from .._models import BaseModel
from ..types.task_retrieve_response import (
    Failed,
    Pending,
    Running,
    Cancelled,
    Succeeded,
    Throttled,
    TaskRetrieveResponse,
)
from ..types.workflow_invocation_retrieve_response import (
    Failed as WIFailed,
    Pending as WIPending,
    Running as WIRunning,
    Cancelled as WICancelled,
    Succeeded as WISucceeded,
    Throttled as WIThrottled,
    WorkflowInvocationRetrieveResponse,
)

if TYPE_CHECKING:
    from .._client import RunwayML, AsyncRunwayML

P = ParamSpec("P")
T = TypeVar("T")

POLL_TIME = 6
POLL_JITTER = 3
DEFAULT_TIMEOUT = 60 * 30  # 30 minutes: long video generations can exceed 10

_IN_PROGRESS_STATUSES = ("THROTTLED", "PENDING", "RUNNING")


class _WaitableResponse(BaseModel):
    # Pydantic v1 serializes ordinary instance attributes, including bound methods.
    _wait: Callable[..., Any] = PrivateAttr()


def _bind_wait_method(response: T, wait: Callable[..., Any]) -> T:
    if PYDANTIC_V1 and isinstance(response, _WaitableResponse):
        response._wait = wait
    else:
        # Pydantic v2 already excludes methods, and loosely parsed responses may
        # lack private attribute storage. Keep the original binding for these and plain models.
        response.wait_for_task_output = types.MethodType(wait, response)  # type: ignore[attr-defined]
    return response


class AwaitableTaskResponseMixin(_WaitableResponse):
    def wait_for_task_output(self, timeout: Union[float, None] = DEFAULT_TIMEOUT) -> TaskRetrieveResponse:
        """
        When called, this will block until the task is complete.

        If the task fails or is cancelled, a `TaskFailedError` will be raised.

        Args:
          timeout: The maximum amount of time to wait for the task to complete in seconds. If not
              specified, the default timeout is 30 minutes. Will raise a `TaskTimeoutError` if the
              task does not complete within the timeout.

        Returns:
          The task details, equivalent to calling `client.tasks.retrieve(task_id)`.
        """
        return cast(TaskRetrieveResponse, self._wait(self, timeout))


class NewTaskCreatedResponse(AwaitableTaskResponseMixin):
    id: str


class AsyncAwaitableTaskResponseMixin(_WaitableResponse):
    async def wait_for_task_output(self, timeout: Union[float, None] = DEFAULT_TIMEOUT) -> TaskRetrieveResponse:
        """
        When called, this will wait until the task is complete.

        If the task fails or is cancelled, a `TaskFailedError` will be raised.

        Args:
          timeout: The maximum amount of time to wait for the task to complete in seconds. If not
              specified, the default timeout is 30 minutes. Will raise a `TaskTimeoutError` if the
              task does not complete within the timeout. Setting this to `None` will wait
              indefinitely (disabling the timeout).

        Returns:
          The task details, equivalent to awaiting `client.tasks.retrieve(task_id)`.
        """
        return cast(TaskRetrieveResponse, await self._wait(self, timeout))


class AsyncNewTaskCreatedResponse(AsyncAwaitableTaskResponseMixin):
    id: str


def create_waitable_resource(base_class: Type[T], client: "RunwayML") -> Type[NewTaskCreatedResponse]:
    class WithClient(base_class):  # type: ignore[valid-type,misc]
        id: str

        def wait_for_task_output(self, timeout: Union[float, None] = DEFAULT_TIMEOUT) -> TaskRetrieveResponse:
            start_time = time.time()
            while True:
                time.sleep(POLL_TIME + random.random() * POLL_JITTER - POLL_JITTER / 2)
                task_details = client.tasks.retrieve(self.id)
                if task_details.status == "SUCCEEDED":
                    return task_details
                if task_details.status == "FAILED" or task_details.status == "CANCELLED":
                    raise TaskFailedError(task_details)
                if timeout is not None and time.time() - start_time > timeout:
                    raise TaskTimeoutError(task_details, timeout)

    WithClient.__name__ = base_class.__name__
    WithClient.__qualname__ = base_class.__qualname__

    return cast(Type[NewTaskCreatedResponse], WithClient)


def create_async_waitable_resource(base_class: Type[T], client: "AsyncRunwayML") -> Type[AsyncNewTaskCreatedResponse]:
    class WithClient(base_class):  # type: ignore[valid-type,misc]
        id: str

        async def wait_for_task_output(self, timeout: Union[float, None] = DEFAULT_TIMEOUT) -> TaskRetrieveResponse:
            start_time = anyio.current_time()
            while True:
                await anyio.sleep(POLL_TIME + random.random() * POLL_JITTER - POLL_JITTER / 2)
                task_details = await client.tasks.retrieve(self.id)
                if task_details.status == "SUCCEEDED":
                    return task_details
                if task_details.status == "FAILED" or task_details.status == "CANCELLED":
                    raise TaskFailedError(task_details)
                if timeout is not None and anyio.current_time() - start_time > timeout:
                    raise TaskTimeoutError(task_details, timeout)

    WithClient.__name__ = base_class.__name__
    WithClient.__qualname__ = base_class.__qualname__

    return cast(Type[AsyncNewTaskCreatedResponse], WithClient)


class TaskFailedError(Exception):
    def __init__(self, task_details: TaskRetrieveResponse):
        self.task_details = task_details
        super().__init__(f"Task failed")


def _format_duration(seconds: float) -> str:
    if seconds >= 60:
        minutes = round(seconds / 60, 1)
        return f"{minutes:g} {'minute' if minutes == 1 else 'minutes'}"
    rounded = round(seconds, 1)
    return f"{rounded:g} {'second' if rounded == 1 else 'seconds'}"


def _timed_out_message(noun: str, details: object, timeout: Union[float, None], retrieve_call: str) -> str:
    """Build the timeout error message.

    When the task is still in progress, say so and how to retrieve it, so callers
    fetch the result instead of creating (and paying for) a new task.
    """
    task_id = getattr(details, "id", "")
    status = getattr(details, "status", "")
    after = f" after {_format_duration(timeout)}" if timeout is not None else ""
    if status not in _IN_PROGRESS_STATUSES:
        return f"Stopped waiting for {noun} {task_id}{after}: unexpected status {status}."
    progress = getattr(details, "progress", None)
    progress_text = f" ({round(progress * 100)}% done)" if isinstance(progress, (int, float)) else ""
    return (
        f"Stopped waiting for {noun} {task_id}{after}, but it is still {status}{progress_text} "
        f"and will keep going. Retrieve it later with {retrieve_call}('{task_id}') instead of creating a new one, "
        f"or pass a longer `timeout` to wait_for_task_output()."
    )


class TaskTimeoutError(Exception):
    def __init__(self, task_details: TaskRetrieveResponse, timeout: Union[float, None] = None):
        """`timeout` is how long the caller waited, in seconds, for the message."""
        self.task_details = task_details
        super().__init__(_timed_out_message("task", task_details, timeout, "client.tasks.retrieve"))


class AwaitablePending(AwaitableTaskResponseMixin, Pending): ...


class AwaitableThrottled(AwaitableTaskResponseMixin, Throttled): ...


class AwaitableCancelled(AwaitableTaskResponseMixin, Cancelled): ...


class AwaitableRunning(AwaitableTaskResponseMixin, Running): ...


class AwaitableFailed(AwaitableTaskResponseMixin, Failed): ...


class AwaitableSucceeded(AwaitableTaskResponseMixin, Succeeded): ...


AwaitableTaskRetrieveResponse: TypeAlias = Annotated[
    Union[
        AwaitablePending, AwaitableThrottled, AwaitableCancelled, AwaitableRunning, AwaitableFailed, AwaitableSucceeded
    ],
    PropertyInfo(discriminator="status"),
]


class AsyncAwaitablePending(AsyncAwaitableTaskResponseMixin, Pending): ...


class AsyncAwaitableThrottled(AsyncAwaitableTaskResponseMixin, Throttled): ...


class AsyncAwaitableCancelled(AsyncAwaitableTaskResponseMixin, Cancelled): ...


class AsyncAwaitableRunning(AsyncAwaitableTaskResponseMixin, Running): ...


class AsyncAwaitableFailed(AsyncAwaitableTaskResponseMixin, Failed): ...


class AsyncAwaitableSucceeded(AsyncAwaitableTaskResponseMixin, Succeeded): ...


AsyncAwaitableTaskRetrieveResponse: TypeAlias = Annotated[
    Union[
        AsyncAwaitablePending,
        AsyncAwaitableThrottled,
        AsyncAwaitableCancelled,
        AsyncAwaitableRunning,
        AsyncAwaitableFailed,
        AsyncAwaitableSucceeded,
    ],
    PropertyInfo(discriminator="status"),
]


def _make_sync_wait_for_task_output(
    client: "RunwayML",
) -> Callable[["AwaitableTaskResponseMixin", Union[float, None]], TaskRetrieveResponse]:
    """Create a wait_for_task_output method bound to the given client."""

    def wait_for_task_output(
        self: "AwaitableTaskResponseMixin", timeout: Union[float, None] = DEFAULT_TIMEOUT
    ) -> TaskRetrieveResponse:
        start_time = time.time()
        while True:
            time.sleep(POLL_TIME + random.random() * POLL_JITTER - POLL_JITTER / 2)
            task_details = client.tasks.retrieve(self.id)  # type: ignore[attr-defined]
            if task_details.status == "SUCCEEDED":
                return task_details
            if task_details.status == "FAILED" or task_details.status == "CANCELLED":
                raise TaskFailedError(task_details)
            if timeout is not None and time.time() - start_time > timeout:
                raise TaskTimeoutError(task_details, timeout)

    return wait_for_task_output


def inject_sync_wait_method(client: "RunwayML", response: T) -> T:
    """Inject the wait_for_task_output method onto the response instance."""
    return _bind_wait_method(response, _make_sync_wait_for_task_output(client))


def _make_async_wait_for_task_output(
    client: "AsyncRunwayML",
) -> Callable[["AsyncAwaitableTaskResponseMixin", Union[float, None]], Coroutine[None, None, TaskRetrieveResponse]]:
    """Create an async wait_for_task_output method bound to the given client."""

    async def wait_for_task_output(
        self: "AsyncAwaitableTaskResponseMixin", timeout: Union[float, None] = DEFAULT_TIMEOUT
    ) -> TaskRetrieveResponse:
        start_time = anyio.current_time()
        while True:
            await anyio.sleep(POLL_TIME + random.random() * POLL_JITTER - POLL_JITTER / 2)
            task_details = await client.tasks.retrieve(self.id)  # type: ignore[attr-defined]
            if task_details.status == "SUCCEEDED":
                return task_details
            if task_details.status == "FAILED" or task_details.status == "CANCELLED":
                raise TaskFailedError(task_details)
            if timeout is not None and anyio.current_time() - start_time > timeout:
                raise TaskTimeoutError(task_details, timeout)

    return wait_for_task_output


def inject_async_wait_method(client: "AsyncRunwayML", response: T) -> T:
    """Inject the async wait_for_task_output method onto the response instance."""
    return _bind_wait_method(response, _make_async_wait_for_task_output(client))


# ---------------------------------------------------------------------------
# Workflow Invocation polling
# ---------------------------------------------------------------------------


class AwaitableWorkflowInvocationResponseMixin(_WaitableResponse):
    def wait_for_task_output(self, timeout: Union[float, None] = DEFAULT_TIMEOUT) -> WorkflowInvocationRetrieveResponse:
        """
        When called, this will block until the workflow invocation is complete.

        If the invocation fails or is cancelled, a `WorkflowInvocationFailedError`
        will be raised.

        Args:
          timeout: The maximum amount of time to wait in seconds. If not specified,
              the default timeout is 30 minutes. Will raise a
              `WorkflowInvocationTimeoutError` if the invocation does not complete
              within the timeout.

        Returns:
          The workflow invocation details, equivalent to calling
          `client.workflow_invocations.retrieve(id)`.
        """
        return cast(WorkflowInvocationRetrieveResponse, self._wait(self, timeout))


class AsyncAwaitableWorkflowInvocationResponseMixin(_WaitableResponse):
    async def wait_for_task_output(
        self, timeout: Union[float, None] = DEFAULT_TIMEOUT
    ) -> WorkflowInvocationRetrieveResponse:
        """
        When called, this will wait until the workflow invocation is complete.

        If the invocation fails or is cancelled, a `WorkflowInvocationFailedError`
        will be raised.

        Args:
          timeout: The maximum amount of time to wait in seconds. If not specified,
              the default timeout is 30 minutes. Will raise a
              `WorkflowInvocationTimeoutError` if the invocation does not complete
              within the timeout. Setting this to `None` will wait indefinitely
              (disabling the timeout).

        Returns:
          The workflow invocation details, equivalent to awaiting
          `client.workflow_invocations.retrieve(id)`.
        """
        return cast(WorkflowInvocationRetrieveResponse, await self._wait(self, timeout))


class AwaitableWIPending(AwaitableWorkflowInvocationResponseMixin, WIPending): ...


class AwaitableWIThrottled(AwaitableWorkflowInvocationResponseMixin, WIThrottled): ...


class AwaitableWICancelled(AwaitableWorkflowInvocationResponseMixin, WICancelled): ...


class AwaitableWIRunning(AwaitableWorkflowInvocationResponseMixin, WIRunning): ...


class AwaitableWIFailed(AwaitableWorkflowInvocationResponseMixin, WIFailed): ...


class AwaitableWISucceeded(AwaitableWorkflowInvocationResponseMixin, WISucceeded): ...


AwaitableWorkflowInvocationRetrieveResponse: TypeAlias = Annotated[
    Union[
        AwaitableWIPending,
        AwaitableWIThrottled,
        AwaitableWICancelled,
        AwaitableWIRunning,
        AwaitableWIFailed,
        AwaitableWISucceeded,
    ],
    PropertyInfo(discriminator="status"),
]


class AsyncAwaitableWIPending(AsyncAwaitableWorkflowInvocationResponseMixin, WIPending): ...


class AsyncAwaitableWIThrottled(AsyncAwaitableWorkflowInvocationResponseMixin, WIThrottled): ...


class AsyncAwaitableWICancelled(AsyncAwaitableWorkflowInvocationResponseMixin, WICancelled): ...


class AsyncAwaitableWIRunning(AsyncAwaitableWorkflowInvocationResponseMixin, WIRunning): ...


class AsyncAwaitableWIFailed(AsyncAwaitableWorkflowInvocationResponseMixin, WIFailed): ...


class AsyncAwaitableWISucceeded(AsyncAwaitableWorkflowInvocationResponseMixin, WISucceeded): ...


AsyncAwaitableWorkflowInvocationRetrieveResponse: TypeAlias = Annotated[
    Union[
        AsyncAwaitableWIPending,
        AsyncAwaitableWIThrottled,
        AsyncAwaitableWICancelled,
        AsyncAwaitableWIRunning,
        AsyncAwaitableWIFailed,
        AsyncAwaitableWISucceeded,
    ],
    PropertyInfo(discriminator="status"),
]


class WorkflowInvocationFailedError(Exception):
    def __init__(self, invocation_details: WorkflowInvocationRetrieveResponse):
        self.invocation_details = invocation_details
        super().__init__("Workflow invocation failed")


class WorkflowInvocationTimeoutError(Exception):
    def __init__(self, invocation_details: WorkflowInvocationRetrieveResponse, timeout: Union[float, None] = None):
        """`timeout` is how long the caller waited, in seconds, for the message."""
        self.invocation_details = invocation_details
        super().__init__(
            _timed_out_message(
                "workflow invocation", invocation_details, timeout, "client.workflow_invocations.retrieve"
            )
        )


def _make_sync_wait_for_workflow_invocation_output(
    client: "RunwayML",
) -> Callable[["AwaitableWorkflowInvocationResponseMixin", Union[float, None]], WorkflowInvocationRetrieveResponse]:
    def wait_for_task_output(
        self: "AwaitableWorkflowInvocationResponseMixin", timeout: Union[float, None] = DEFAULT_TIMEOUT
    ) -> WorkflowInvocationRetrieveResponse:
        start_time = time.time()
        while True:
            time.sleep(POLL_TIME + random.random() * POLL_JITTER - POLL_JITTER / 2)
            details = client.workflow_invocations.retrieve(self.id)  # type: ignore[attr-defined]
            if details.status == "SUCCEEDED":
                return details
            if details.status == "FAILED" or details.status == "CANCELLED":
                raise WorkflowInvocationFailedError(details)
            if timeout is not None and time.time() - start_time > timeout:
                raise WorkflowInvocationTimeoutError(details, timeout)

    return wait_for_task_output


def inject_sync_workflow_invocation_wait_method(client: "RunwayML", response: T) -> T:
    return _bind_wait_method(response, _make_sync_wait_for_workflow_invocation_output(client))


def _make_async_wait_for_workflow_invocation_output(
    client: "AsyncRunwayML",
) -> Callable[
    ["AsyncAwaitableWorkflowInvocationResponseMixin", Union[float, None]],
    Coroutine[None, None, WorkflowInvocationRetrieveResponse],
]:
    async def wait_for_task_output(
        self: "AsyncAwaitableWorkflowInvocationResponseMixin", timeout: Union[float, None] = DEFAULT_TIMEOUT
    ) -> WorkflowInvocationRetrieveResponse:
        start_time = anyio.current_time()
        while True:
            await anyio.sleep(POLL_TIME + random.random() * POLL_JITTER - POLL_JITTER / 2)
            details = await client.workflow_invocations.retrieve(self.id)  # type: ignore[attr-defined]
            if details.status == "SUCCEEDED":
                return details
            if details.status == "FAILED" or details.status == "CANCELLED":
                raise WorkflowInvocationFailedError(details)
            if timeout is not None and anyio.current_time() - start_time > timeout:
                raise WorkflowInvocationTimeoutError(details, timeout)

    return wait_for_task_output


def inject_async_workflow_invocation_wait_method(client: "AsyncRunwayML", response: T) -> T:
    return _bind_wait_method(response, _make_async_wait_for_workflow_invocation_output(client))
