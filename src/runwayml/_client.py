# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import TYPE_CHECKING, Any, Mapping
from typing_extensions import Self, override

import httpx

from . import _exceptions
from ._qs import Querystring
from ._types import (
    Omit,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
    not_given,
)
from ._utils import (
    is_given,
    is_mapping_t,
    get_async_library,
)
from ._compat import cached_property
from ._version import __version__
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._exceptions import RunwayMLError, APIStatusError
from ._base_client import (
    DEFAULT_MAX_RETRIES,
    SyncAPIClient,
    AsyncAPIClient,
)

if TYPE_CHECKING:
    from .resources import (
        tasks,
        voices,
        avatars,
        recipes,
        routers,
        uploads,
        generate,
        documents,
        workflows,
        organization,
        sound_effect,
        text_to_mesh,
        video_to_hdr,
        avatar_videos,
        image_to_mesh,
        image_upscale,
        model_catalog,
        text_to_image,
        text_to_music,
        text_to_video,
        video_upscale,
        voice_dubbing,
        image_to_video,
        text_to_speech,
        video_to_audio,
        video_to_video,
        image_to_vector,
        voice_isolation,
        speech_to_speech,
        realtime_sessions,
        avatar_conversations,
        workflow_invocations,
        character_performance,
    )
    from .resources.tasks import TasksResource, AsyncTasksResource
    from .resources.voices import VoicesResource, AsyncVoicesResource
    from .resources.avatars import AvatarsResource, AsyncAvatarsResource
    from .resources.recipes import RecipesResource, AsyncRecipesResource
    from .resources.routers import RoutersResource, AsyncRoutersResource
    from .resources.uploads import UploadsResource, AsyncUploadsResource
    from .resources.documents import DocumentsResource, AsyncDocumentsResource
    from .resources.workflows import WorkflowsResource, AsyncWorkflowsResource
    from .resources.sound_effect import SoundEffectResource, AsyncSoundEffectResource
    from .resources.text_to_mesh import TextToMeshResource, AsyncTextToMeshResource
    from .resources.video_to_hdr import VideoToHdrResource, AsyncVideoToHdrResource
    from .resources.avatar_videos import AvatarVideosResource, AsyncAvatarVideosResource
    from .resources.image_to_mesh import ImageToMeshResource, AsyncImageToMeshResource
    from .resources.image_upscale import ImageUpscaleResource, AsyncImageUpscaleResource
    from .resources.model_catalog import ModelCatalogResource, AsyncModelCatalogResource
    from .resources.text_to_image import TextToImageResource, AsyncTextToImageResource
    from .resources.text_to_music import TextToMusicResource, AsyncTextToMusicResource
    from .resources.text_to_video import TextToVideoResource, AsyncTextToVideoResource
    from .resources.video_upscale import VideoUpscaleResource, AsyncVideoUpscaleResource
    from .resources.voice_dubbing import VoiceDubbingResource, AsyncVoiceDubbingResource
    from .resources.image_to_video import ImageToVideoResource, AsyncImageToVideoResource
    from .resources.text_to_speech import TextToSpeechResource, AsyncTextToSpeechResource
    from .resources.video_to_audio import VideoToAudioResource, AsyncVideoToAudioResource
    from .resources.video_to_video import VideoToVideoResource, AsyncVideoToVideoResource
    from .resources.image_to_vector import ImageToVectorResource, AsyncImageToVectorResource
    from .resources.voice_isolation import VoiceIsolationResource, AsyncVoiceIsolationResource
    from .resources.speech_to_speech import SpeechToSpeechResource, AsyncSpeechToSpeechResource
    from .resources.generate.generate import GenerateResource, AsyncGenerateResource
    from .resources.realtime_sessions import RealtimeSessionsResource, AsyncRealtimeSessionsResource
    from .resources.avatar_conversations import AvatarConversationsResource, AsyncAvatarConversationsResource
    from .resources.workflow_invocations import WorkflowInvocationsResource, AsyncWorkflowInvocationsResource
    from .resources.character_performance import CharacterPerformanceResource, AsyncCharacterPerformanceResource
    from .resources.organization.organization import OrganizationResource, AsyncOrganizationResource

__all__ = [
    "Timeout",
    "Transport",
    "ProxiesTypes",
    "RequestOptions",
    "RunwayML",
    "AsyncRunwayML",
    "Client",
    "AsyncClient",
]


class RunwayML(SyncAPIClient):
    # client options
    api_key: str
    runway_version: str

    def __init__(
        self,
        *,
        api_key: str | None = None,
        runway_version: str | None = "2024-11-06",
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#client) for more details.
        http_client: httpx.Client | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new synchronous RunwayML client instance.

        This automatically infers the `api_key` argument from the `RUNWAYML_API_SECRET` environment variable if it is not provided.
        """
        if api_key is None:
            api_key = os.environ.get("RUNWAYML_API_SECRET")
        if api_key is None:
            raise RunwayMLError(
                "The api_key client option must be set either by passing api_key to the client or by setting the RUNWAYML_API_SECRET environment variable"
            )
        self.api_key = api_key

        if runway_version is None:
            runway_version = "2024-11-06"
        self.runway_version = runway_version

        if base_url is None:
            base_url = os.environ.get("RUNWAYML_BASE_URL")
        if base_url is None:
            base_url = f"https://api.dev.runwayml.com"

        custom_headers_env = os.environ.get("RUNWAYML_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def tasks(self) -> TasksResource:
        """Endpoints for managing tasks that have been submitted."""
        from .resources.tasks import TasksResource

        return TasksResource(self)

    @cached_property
    def uploads(self) -> UploadsResource:
        from .resources.uploads import UploadsResource

        return UploadsResource(self)

    @cached_property
    def image_to_video(self) -> ImageToVideoResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_video import ImageToVideoResource

        return ImageToVideoResource(self)

    @cached_property
    def video_to_video(self) -> VideoToVideoResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_video import VideoToVideoResource

        return VideoToVideoResource(self)

    @cached_property
    def video_to_audio(self) -> VideoToAudioResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_audio import VideoToAudioResource

        return VideoToAudioResource(self)

    @cached_property
    def video_to_hdr(self) -> VideoToHdrResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_hdr import VideoToHdrResource

        return VideoToHdrResource(self)

    @cached_property
    def text_to_video(self) -> TextToVideoResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_video import TextToVideoResource

        return TextToVideoResource(self)

    @cached_property
    def text_to_image(self) -> TextToImageResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_image import TextToImageResource

        return TextToImageResource(self)

    @cached_property
    def image_to_vector(self) -> ImageToVectorResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_vector import ImageToVectorResource

        return ImageToVectorResource(self)

    @cached_property
    def text_to_music(self) -> TextToMusicResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_music import TextToMusicResource

        return TextToMusicResource(self)

    @cached_property
    def text_to_mesh(self) -> TextToMeshResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_mesh import TextToMeshResource

        return TextToMeshResource(self)

    @cached_property
    def image_to_mesh(self) -> ImageToMeshResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_mesh import ImageToMeshResource

        return ImageToMeshResource(self)

    @cached_property
    def character_performance(self) -> CharacterPerformanceResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.character_performance import CharacterPerformanceResource

        return CharacterPerformanceResource(self)

    @cached_property
    def text_to_speech(self) -> TextToSpeechResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_speech import TextToSpeechResource

        return TextToSpeechResource(self)

    @cached_property
    def sound_effect(self) -> SoundEffectResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.sound_effect import SoundEffectResource

        return SoundEffectResource(self)

    @cached_property
    def voice_isolation(self) -> VoiceIsolationResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_isolation import VoiceIsolationResource

        return VoiceIsolationResource(self)

    @cached_property
    def voice_dubbing(self) -> VoiceDubbingResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_dubbing import VoiceDubbingResource

        return VoiceDubbingResource(self)

    @cached_property
    def speech_to_speech(self) -> SpeechToSpeechResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.speech_to_speech import SpeechToSpeechResource

        return SpeechToSpeechResource(self)

    @cached_property
    def image_upscale(self) -> ImageUpscaleResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_upscale import ImageUpscaleResource

        return ImageUpscaleResource(self)

    @cached_property
    def video_upscale(self) -> VideoUpscaleResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_upscale import VideoUpscaleResource

        return VideoUpscaleResource(self)

    @cached_property
    def generate(self) -> GenerateResource:
        from .resources.generate import GenerateResource

        return GenerateResource(self)

    @cached_property
    def routers(self) -> RoutersResource:
        from .resources.routers import RoutersResource

        return RoutersResource(self)

    @cached_property
    def organization(self) -> OrganizationResource:
        from .resources.organization import OrganizationResource

        return OrganizationResource(self)

    @cached_property
    def avatars(self) -> AvatarsResource:
        from .resources.avatars import AvatarsResource

        return AvatarsResource(self)

    @cached_property
    def avatar_conversations(self) -> AvatarConversationsResource:
        from .resources.avatar_conversations import AvatarConversationsResource

        return AvatarConversationsResource(self)

    @cached_property
    def avatar_videos(self) -> AvatarVideosResource:
        from .resources.avatar_videos import AvatarVideosResource

        return AvatarVideosResource(self)

    @cached_property
    def documents(self) -> DocumentsResource:
        from .resources.documents import DocumentsResource

        return DocumentsResource(self)

    @cached_property
    def realtime_sessions(self) -> RealtimeSessionsResource:
        from .resources.realtime_sessions import RealtimeSessionsResource

        return RealtimeSessionsResource(self)

    @cached_property
    def recipes(self) -> RecipesResource:
        from .resources.recipes import RecipesResource

        return RecipesResource(self)

    @cached_property
    def voices(self) -> VoicesResource:
        from .resources.voices import VoicesResource

        return VoicesResource(self)

    @cached_property
    def workflows(self) -> WorkflowsResource:
        from .resources.workflows import WorkflowsResource

        return WorkflowsResource(self)

    @cached_property
    def model_catalog(self) -> ModelCatalogResource:
        from .resources.model_catalog import ModelCatalogResource

        return ModelCatalogResource(self)

    @cached_property
    def workflow_invocations(self) -> WorkflowInvocationsResource:
        from .resources.workflow_invocations import WorkflowInvocationsResource

        return WorkflowInvocationsResource(self)

    @cached_property
    def with_raw_response(self) -> RunwayMLWithRawResponse:
        return RunwayMLWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RunwayMLWithStreamedResponse:
        return RunwayMLWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        api_key = self.api_key
        return {"Authorization": f"Bearer {api_key}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": "false",
            "X-Runway-Version": self.runway_version,
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        api_key: str | None = None,
        runway_version: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            api_key=api_key or self.api_key,
            runway_version=runway_version or self.runway_version,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class AsyncRunwayML(AsyncAPIClient):
    # client options
    api_key: str
    runway_version: str

    def __init__(
        self,
        *,
        api_key: str | None = None,
        runway_version: str | None = "2024-11-06",
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultAsyncHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#asyncclient) for more details.
        http_client: httpx.AsyncClient | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new async AsyncRunwayML client instance.

        This automatically infers the `api_key` argument from the `RUNWAYML_API_SECRET` environment variable if it is not provided.
        """
        if api_key is None:
            api_key = os.environ.get("RUNWAYML_API_SECRET")
        if api_key is None:
            raise RunwayMLError(
                "The api_key client option must be set either by passing api_key to the client or by setting the RUNWAYML_API_SECRET environment variable"
            )
        self.api_key = api_key

        if runway_version is None:
            runway_version = "2024-11-06"
        self.runway_version = runway_version

        if base_url is None:
            base_url = os.environ.get("RUNWAYML_BASE_URL")
        if base_url is None:
            base_url = f"https://api.dev.runwayml.com"

        custom_headers_env = os.environ.get("RUNWAYML_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def tasks(self) -> AsyncTasksResource:
        """Endpoints for managing tasks that have been submitted."""
        from .resources.tasks import AsyncTasksResource

        return AsyncTasksResource(self)

    @cached_property
    def uploads(self) -> AsyncUploadsResource:
        from .resources.uploads import AsyncUploadsResource

        return AsyncUploadsResource(self)

    @cached_property
    def image_to_video(self) -> AsyncImageToVideoResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_video import AsyncImageToVideoResource

        return AsyncImageToVideoResource(self)

    @cached_property
    def video_to_video(self) -> AsyncVideoToVideoResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_video import AsyncVideoToVideoResource

        return AsyncVideoToVideoResource(self)

    @cached_property
    def video_to_audio(self) -> AsyncVideoToAudioResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_audio import AsyncVideoToAudioResource

        return AsyncVideoToAudioResource(self)

    @cached_property
    def video_to_hdr(self) -> AsyncVideoToHdrResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_hdr import AsyncVideoToHdrResource

        return AsyncVideoToHdrResource(self)

    @cached_property
    def text_to_video(self) -> AsyncTextToVideoResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_video import AsyncTextToVideoResource

        return AsyncTextToVideoResource(self)

    @cached_property
    def text_to_image(self) -> AsyncTextToImageResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_image import AsyncTextToImageResource

        return AsyncTextToImageResource(self)

    @cached_property
    def image_to_vector(self) -> AsyncImageToVectorResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_vector import AsyncImageToVectorResource

        return AsyncImageToVectorResource(self)

    @cached_property
    def text_to_music(self) -> AsyncTextToMusicResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_music import AsyncTextToMusicResource

        return AsyncTextToMusicResource(self)

    @cached_property
    def text_to_mesh(self) -> AsyncTextToMeshResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_mesh import AsyncTextToMeshResource

        return AsyncTextToMeshResource(self)

    @cached_property
    def image_to_mesh(self) -> AsyncImageToMeshResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_mesh import AsyncImageToMeshResource

        return AsyncImageToMeshResource(self)

    @cached_property
    def character_performance(self) -> AsyncCharacterPerformanceResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.character_performance import AsyncCharacterPerformanceResource

        return AsyncCharacterPerformanceResource(self)

    @cached_property
    def text_to_speech(self) -> AsyncTextToSpeechResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_speech import AsyncTextToSpeechResource

        return AsyncTextToSpeechResource(self)

    @cached_property
    def sound_effect(self) -> AsyncSoundEffectResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.sound_effect import AsyncSoundEffectResource

        return AsyncSoundEffectResource(self)

    @cached_property
    def voice_isolation(self) -> AsyncVoiceIsolationResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_isolation import AsyncVoiceIsolationResource

        return AsyncVoiceIsolationResource(self)

    @cached_property
    def voice_dubbing(self) -> AsyncVoiceDubbingResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_dubbing import AsyncVoiceDubbingResource

        return AsyncVoiceDubbingResource(self)

    @cached_property
    def speech_to_speech(self) -> AsyncSpeechToSpeechResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.speech_to_speech import AsyncSpeechToSpeechResource

        return AsyncSpeechToSpeechResource(self)

    @cached_property
    def image_upscale(self) -> AsyncImageUpscaleResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_upscale import AsyncImageUpscaleResource

        return AsyncImageUpscaleResource(self)

    @cached_property
    def video_upscale(self) -> AsyncVideoUpscaleResource:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_upscale import AsyncVideoUpscaleResource

        return AsyncVideoUpscaleResource(self)

    @cached_property
    def generate(self) -> AsyncGenerateResource:
        from .resources.generate import AsyncGenerateResource

        return AsyncGenerateResource(self)

    @cached_property
    def routers(self) -> AsyncRoutersResource:
        from .resources.routers import AsyncRoutersResource

        return AsyncRoutersResource(self)

    @cached_property
    def organization(self) -> AsyncOrganizationResource:
        from .resources.organization import AsyncOrganizationResource

        return AsyncOrganizationResource(self)

    @cached_property
    def avatars(self) -> AsyncAvatarsResource:
        from .resources.avatars import AsyncAvatarsResource

        return AsyncAvatarsResource(self)

    @cached_property
    def avatar_conversations(self) -> AsyncAvatarConversationsResource:
        from .resources.avatar_conversations import AsyncAvatarConversationsResource

        return AsyncAvatarConversationsResource(self)

    @cached_property
    def avatar_videos(self) -> AsyncAvatarVideosResource:
        from .resources.avatar_videos import AsyncAvatarVideosResource

        return AsyncAvatarVideosResource(self)

    @cached_property
    def documents(self) -> AsyncDocumentsResource:
        from .resources.documents import AsyncDocumentsResource

        return AsyncDocumentsResource(self)

    @cached_property
    def realtime_sessions(self) -> AsyncRealtimeSessionsResource:
        from .resources.realtime_sessions import AsyncRealtimeSessionsResource

        return AsyncRealtimeSessionsResource(self)

    @cached_property
    def recipes(self) -> AsyncRecipesResource:
        from .resources.recipes import AsyncRecipesResource

        return AsyncRecipesResource(self)

    @cached_property
    def voices(self) -> AsyncVoicesResource:
        from .resources.voices import AsyncVoicesResource

        return AsyncVoicesResource(self)

    @cached_property
    def workflows(self) -> AsyncWorkflowsResource:
        from .resources.workflows import AsyncWorkflowsResource

        return AsyncWorkflowsResource(self)

    @cached_property
    def model_catalog(self) -> AsyncModelCatalogResource:
        from .resources.model_catalog import AsyncModelCatalogResource

        return AsyncModelCatalogResource(self)

    @cached_property
    def workflow_invocations(self) -> AsyncWorkflowInvocationsResource:
        from .resources.workflow_invocations import AsyncWorkflowInvocationsResource

        return AsyncWorkflowInvocationsResource(self)

    @cached_property
    def with_raw_response(self) -> AsyncRunwayMLWithRawResponse:
        return AsyncRunwayMLWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRunwayMLWithStreamedResponse:
        return AsyncRunwayMLWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        api_key = self.api_key
        return {"Authorization": f"Bearer {api_key}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": f"async:{get_async_library()}",
            "X-Runway-Version": self.runway_version,
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        api_key: str | None = None,
        runway_version: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            api_key=api_key or self.api_key,
            runway_version=runway_version or self.runway_version,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class RunwayMLWithRawResponse:
    _client: RunwayML

    def __init__(self, client: RunwayML) -> None:
        self._client = client

    @cached_property
    def tasks(self) -> tasks.TasksResourceWithRawResponse:
        """Endpoints for managing tasks that have been submitted."""
        from .resources.tasks import TasksResourceWithRawResponse

        return TasksResourceWithRawResponse(self._client.tasks)

    @cached_property
    def uploads(self) -> uploads.UploadsResourceWithRawResponse:
        from .resources.uploads import UploadsResourceWithRawResponse

        return UploadsResourceWithRawResponse(self._client.uploads)

    @cached_property
    def image_to_video(self) -> image_to_video.ImageToVideoResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_video import ImageToVideoResourceWithRawResponse

        return ImageToVideoResourceWithRawResponse(self._client.image_to_video)

    @cached_property
    def video_to_video(self) -> video_to_video.VideoToVideoResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_video import VideoToVideoResourceWithRawResponse

        return VideoToVideoResourceWithRawResponse(self._client.video_to_video)

    @cached_property
    def video_to_audio(self) -> video_to_audio.VideoToAudioResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_audio import VideoToAudioResourceWithRawResponse

        return VideoToAudioResourceWithRawResponse(self._client.video_to_audio)

    @cached_property
    def video_to_hdr(self) -> video_to_hdr.VideoToHdrResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_hdr import VideoToHdrResourceWithRawResponse

        return VideoToHdrResourceWithRawResponse(self._client.video_to_hdr)

    @cached_property
    def text_to_video(self) -> text_to_video.TextToVideoResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_video import TextToVideoResourceWithRawResponse

        return TextToVideoResourceWithRawResponse(self._client.text_to_video)

    @cached_property
    def text_to_image(self) -> text_to_image.TextToImageResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_image import TextToImageResourceWithRawResponse

        return TextToImageResourceWithRawResponse(self._client.text_to_image)

    @cached_property
    def image_to_vector(self) -> image_to_vector.ImageToVectorResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_vector import ImageToVectorResourceWithRawResponse

        return ImageToVectorResourceWithRawResponse(self._client.image_to_vector)

    @cached_property
    def text_to_music(self) -> text_to_music.TextToMusicResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_music import TextToMusicResourceWithRawResponse

        return TextToMusicResourceWithRawResponse(self._client.text_to_music)

    @cached_property
    def text_to_mesh(self) -> text_to_mesh.TextToMeshResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_mesh import TextToMeshResourceWithRawResponse

        return TextToMeshResourceWithRawResponse(self._client.text_to_mesh)

    @cached_property
    def image_to_mesh(self) -> image_to_mesh.ImageToMeshResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_mesh import ImageToMeshResourceWithRawResponse

        return ImageToMeshResourceWithRawResponse(self._client.image_to_mesh)

    @cached_property
    def character_performance(self) -> character_performance.CharacterPerformanceResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.character_performance import CharacterPerformanceResourceWithRawResponse

        return CharacterPerformanceResourceWithRawResponse(self._client.character_performance)

    @cached_property
    def text_to_speech(self) -> text_to_speech.TextToSpeechResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_speech import TextToSpeechResourceWithRawResponse

        return TextToSpeechResourceWithRawResponse(self._client.text_to_speech)

    @cached_property
    def sound_effect(self) -> sound_effect.SoundEffectResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.sound_effect import SoundEffectResourceWithRawResponse

        return SoundEffectResourceWithRawResponse(self._client.sound_effect)

    @cached_property
    def voice_isolation(self) -> voice_isolation.VoiceIsolationResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_isolation import VoiceIsolationResourceWithRawResponse

        return VoiceIsolationResourceWithRawResponse(self._client.voice_isolation)

    @cached_property
    def voice_dubbing(self) -> voice_dubbing.VoiceDubbingResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_dubbing import VoiceDubbingResourceWithRawResponse

        return VoiceDubbingResourceWithRawResponse(self._client.voice_dubbing)

    @cached_property
    def speech_to_speech(self) -> speech_to_speech.SpeechToSpeechResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.speech_to_speech import SpeechToSpeechResourceWithRawResponse

        return SpeechToSpeechResourceWithRawResponse(self._client.speech_to_speech)

    @cached_property
    def image_upscale(self) -> image_upscale.ImageUpscaleResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_upscale import ImageUpscaleResourceWithRawResponse

        return ImageUpscaleResourceWithRawResponse(self._client.image_upscale)

    @cached_property
    def video_upscale(self) -> video_upscale.VideoUpscaleResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_upscale import VideoUpscaleResourceWithRawResponse

        return VideoUpscaleResourceWithRawResponse(self._client.video_upscale)

    @cached_property
    def generate(self) -> generate.GenerateResourceWithRawResponse:
        from .resources.generate import GenerateResourceWithRawResponse

        return GenerateResourceWithRawResponse(self._client.generate)

    @cached_property
    def routers(self) -> routers.RoutersResourceWithRawResponse:
        from .resources.routers import RoutersResourceWithRawResponse

        return RoutersResourceWithRawResponse(self._client.routers)

    @cached_property
    def organization(self) -> organization.OrganizationResourceWithRawResponse:
        from .resources.organization import OrganizationResourceWithRawResponse

        return OrganizationResourceWithRawResponse(self._client.organization)

    @cached_property
    def avatars(self) -> avatars.AvatarsResourceWithRawResponse:
        from .resources.avatars import AvatarsResourceWithRawResponse

        return AvatarsResourceWithRawResponse(self._client.avatars)

    @cached_property
    def avatar_conversations(self) -> avatar_conversations.AvatarConversationsResourceWithRawResponse:
        from .resources.avatar_conversations import AvatarConversationsResourceWithRawResponse

        return AvatarConversationsResourceWithRawResponse(self._client.avatar_conversations)

    @cached_property
    def avatar_videos(self) -> avatar_videos.AvatarVideosResourceWithRawResponse:
        from .resources.avatar_videos import AvatarVideosResourceWithRawResponse

        return AvatarVideosResourceWithRawResponse(self._client.avatar_videos)

    @cached_property
    def documents(self) -> documents.DocumentsResourceWithRawResponse:
        from .resources.documents import DocumentsResourceWithRawResponse

        return DocumentsResourceWithRawResponse(self._client.documents)

    @cached_property
    def realtime_sessions(self) -> realtime_sessions.RealtimeSessionsResourceWithRawResponse:
        from .resources.realtime_sessions import RealtimeSessionsResourceWithRawResponse

        return RealtimeSessionsResourceWithRawResponse(self._client.realtime_sessions)

    @cached_property
    def recipes(self) -> recipes.RecipesResourceWithRawResponse:
        from .resources.recipes import RecipesResourceWithRawResponse

        return RecipesResourceWithRawResponse(self._client.recipes)

    @cached_property
    def voices(self) -> voices.VoicesResourceWithRawResponse:
        from .resources.voices import VoicesResourceWithRawResponse

        return VoicesResourceWithRawResponse(self._client.voices)

    @cached_property
    def workflows(self) -> workflows.WorkflowsResourceWithRawResponse:
        from .resources.workflows import WorkflowsResourceWithRawResponse

        return WorkflowsResourceWithRawResponse(self._client.workflows)

    @cached_property
    def model_catalog(self) -> model_catalog.ModelCatalogResourceWithRawResponse:
        from .resources.model_catalog import ModelCatalogResourceWithRawResponse

        return ModelCatalogResourceWithRawResponse(self._client.model_catalog)

    @cached_property
    def workflow_invocations(self) -> workflow_invocations.WorkflowInvocationsResourceWithRawResponse:
        from .resources.workflow_invocations import WorkflowInvocationsResourceWithRawResponse

        return WorkflowInvocationsResourceWithRawResponse(self._client.workflow_invocations)


class AsyncRunwayMLWithRawResponse:
    _client: AsyncRunwayML

    def __init__(self, client: AsyncRunwayML) -> None:
        self._client = client

    @cached_property
    def tasks(self) -> tasks.AsyncTasksResourceWithRawResponse:
        """Endpoints for managing tasks that have been submitted."""
        from .resources.tasks import AsyncTasksResourceWithRawResponse

        return AsyncTasksResourceWithRawResponse(self._client.tasks)

    @cached_property
    def uploads(self) -> uploads.AsyncUploadsResourceWithRawResponse:
        from .resources.uploads import AsyncUploadsResourceWithRawResponse

        return AsyncUploadsResourceWithRawResponse(self._client.uploads)

    @cached_property
    def image_to_video(self) -> image_to_video.AsyncImageToVideoResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_video import AsyncImageToVideoResourceWithRawResponse

        return AsyncImageToVideoResourceWithRawResponse(self._client.image_to_video)

    @cached_property
    def video_to_video(self) -> video_to_video.AsyncVideoToVideoResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_video import AsyncVideoToVideoResourceWithRawResponse

        return AsyncVideoToVideoResourceWithRawResponse(self._client.video_to_video)

    @cached_property
    def video_to_audio(self) -> video_to_audio.AsyncVideoToAudioResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_audio import AsyncVideoToAudioResourceWithRawResponse

        return AsyncVideoToAudioResourceWithRawResponse(self._client.video_to_audio)

    @cached_property
    def video_to_hdr(self) -> video_to_hdr.AsyncVideoToHdrResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_hdr import AsyncVideoToHdrResourceWithRawResponse

        return AsyncVideoToHdrResourceWithRawResponse(self._client.video_to_hdr)

    @cached_property
    def text_to_video(self) -> text_to_video.AsyncTextToVideoResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_video import AsyncTextToVideoResourceWithRawResponse

        return AsyncTextToVideoResourceWithRawResponse(self._client.text_to_video)

    @cached_property
    def text_to_image(self) -> text_to_image.AsyncTextToImageResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_image import AsyncTextToImageResourceWithRawResponse

        return AsyncTextToImageResourceWithRawResponse(self._client.text_to_image)

    @cached_property
    def image_to_vector(self) -> image_to_vector.AsyncImageToVectorResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_vector import AsyncImageToVectorResourceWithRawResponse

        return AsyncImageToVectorResourceWithRawResponse(self._client.image_to_vector)

    @cached_property
    def text_to_music(self) -> text_to_music.AsyncTextToMusicResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_music import AsyncTextToMusicResourceWithRawResponse

        return AsyncTextToMusicResourceWithRawResponse(self._client.text_to_music)

    @cached_property
    def text_to_mesh(self) -> text_to_mesh.AsyncTextToMeshResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_mesh import AsyncTextToMeshResourceWithRawResponse

        return AsyncTextToMeshResourceWithRawResponse(self._client.text_to_mesh)

    @cached_property
    def image_to_mesh(self) -> image_to_mesh.AsyncImageToMeshResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_mesh import AsyncImageToMeshResourceWithRawResponse

        return AsyncImageToMeshResourceWithRawResponse(self._client.image_to_mesh)

    @cached_property
    def character_performance(self) -> character_performance.AsyncCharacterPerformanceResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.character_performance import AsyncCharacterPerformanceResourceWithRawResponse

        return AsyncCharacterPerformanceResourceWithRawResponse(self._client.character_performance)

    @cached_property
    def text_to_speech(self) -> text_to_speech.AsyncTextToSpeechResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_speech import AsyncTextToSpeechResourceWithRawResponse

        return AsyncTextToSpeechResourceWithRawResponse(self._client.text_to_speech)

    @cached_property
    def sound_effect(self) -> sound_effect.AsyncSoundEffectResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.sound_effect import AsyncSoundEffectResourceWithRawResponse

        return AsyncSoundEffectResourceWithRawResponse(self._client.sound_effect)

    @cached_property
    def voice_isolation(self) -> voice_isolation.AsyncVoiceIsolationResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_isolation import AsyncVoiceIsolationResourceWithRawResponse

        return AsyncVoiceIsolationResourceWithRawResponse(self._client.voice_isolation)

    @cached_property
    def voice_dubbing(self) -> voice_dubbing.AsyncVoiceDubbingResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_dubbing import AsyncVoiceDubbingResourceWithRawResponse

        return AsyncVoiceDubbingResourceWithRawResponse(self._client.voice_dubbing)

    @cached_property
    def speech_to_speech(self) -> speech_to_speech.AsyncSpeechToSpeechResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.speech_to_speech import AsyncSpeechToSpeechResourceWithRawResponse

        return AsyncSpeechToSpeechResourceWithRawResponse(self._client.speech_to_speech)

    @cached_property
    def image_upscale(self) -> image_upscale.AsyncImageUpscaleResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_upscale import AsyncImageUpscaleResourceWithRawResponse

        return AsyncImageUpscaleResourceWithRawResponse(self._client.image_upscale)

    @cached_property
    def video_upscale(self) -> video_upscale.AsyncVideoUpscaleResourceWithRawResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_upscale import AsyncVideoUpscaleResourceWithRawResponse

        return AsyncVideoUpscaleResourceWithRawResponse(self._client.video_upscale)

    @cached_property
    def generate(self) -> generate.AsyncGenerateResourceWithRawResponse:
        from .resources.generate import AsyncGenerateResourceWithRawResponse

        return AsyncGenerateResourceWithRawResponse(self._client.generate)

    @cached_property
    def routers(self) -> routers.AsyncRoutersResourceWithRawResponse:
        from .resources.routers import AsyncRoutersResourceWithRawResponse

        return AsyncRoutersResourceWithRawResponse(self._client.routers)

    @cached_property
    def organization(self) -> organization.AsyncOrganizationResourceWithRawResponse:
        from .resources.organization import AsyncOrganizationResourceWithRawResponse

        return AsyncOrganizationResourceWithRawResponse(self._client.organization)

    @cached_property
    def avatars(self) -> avatars.AsyncAvatarsResourceWithRawResponse:
        from .resources.avatars import AsyncAvatarsResourceWithRawResponse

        return AsyncAvatarsResourceWithRawResponse(self._client.avatars)

    @cached_property
    def avatar_conversations(self) -> avatar_conversations.AsyncAvatarConversationsResourceWithRawResponse:
        from .resources.avatar_conversations import AsyncAvatarConversationsResourceWithRawResponse

        return AsyncAvatarConversationsResourceWithRawResponse(self._client.avatar_conversations)

    @cached_property
    def avatar_videos(self) -> avatar_videos.AsyncAvatarVideosResourceWithRawResponse:
        from .resources.avatar_videos import AsyncAvatarVideosResourceWithRawResponse

        return AsyncAvatarVideosResourceWithRawResponse(self._client.avatar_videos)

    @cached_property
    def documents(self) -> documents.AsyncDocumentsResourceWithRawResponse:
        from .resources.documents import AsyncDocumentsResourceWithRawResponse

        return AsyncDocumentsResourceWithRawResponse(self._client.documents)

    @cached_property
    def realtime_sessions(self) -> realtime_sessions.AsyncRealtimeSessionsResourceWithRawResponse:
        from .resources.realtime_sessions import AsyncRealtimeSessionsResourceWithRawResponse

        return AsyncRealtimeSessionsResourceWithRawResponse(self._client.realtime_sessions)

    @cached_property
    def recipes(self) -> recipes.AsyncRecipesResourceWithRawResponse:
        from .resources.recipes import AsyncRecipesResourceWithRawResponse

        return AsyncRecipesResourceWithRawResponse(self._client.recipes)

    @cached_property
    def voices(self) -> voices.AsyncVoicesResourceWithRawResponse:
        from .resources.voices import AsyncVoicesResourceWithRawResponse

        return AsyncVoicesResourceWithRawResponse(self._client.voices)

    @cached_property
    def workflows(self) -> workflows.AsyncWorkflowsResourceWithRawResponse:
        from .resources.workflows import AsyncWorkflowsResourceWithRawResponse

        return AsyncWorkflowsResourceWithRawResponse(self._client.workflows)

    @cached_property
    def model_catalog(self) -> model_catalog.AsyncModelCatalogResourceWithRawResponse:
        from .resources.model_catalog import AsyncModelCatalogResourceWithRawResponse

        return AsyncModelCatalogResourceWithRawResponse(self._client.model_catalog)

    @cached_property
    def workflow_invocations(self) -> workflow_invocations.AsyncWorkflowInvocationsResourceWithRawResponse:
        from .resources.workflow_invocations import AsyncWorkflowInvocationsResourceWithRawResponse

        return AsyncWorkflowInvocationsResourceWithRawResponse(self._client.workflow_invocations)


class RunwayMLWithStreamedResponse:
    _client: RunwayML

    def __init__(self, client: RunwayML) -> None:
        self._client = client

    @cached_property
    def tasks(self) -> tasks.TasksResourceWithStreamingResponse:
        """Endpoints for managing tasks that have been submitted."""
        from .resources.tasks import TasksResourceWithStreamingResponse

        return TasksResourceWithStreamingResponse(self._client.tasks)

    @cached_property
    def uploads(self) -> uploads.UploadsResourceWithStreamingResponse:
        from .resources.uploads import UploadsResourceWithStreamingResponse

        return UploadsResourceWithStreamingResponse(self._client.uploads)

    @cached_property
    def image_to_video(self) -> image_to_video.ImageToVideoResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_video import ImageToVideoResourceWithStreamingResponse

        return ImageToVideoResourceWithStreamingResponse(self._client.image_to_video)

    @cached_property
    def video_to_video(self) -> video_to_video.VideoToVideoResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_video import VideoToVideoResourceWithStreamingResponse

        return VideoToVideoResourceWithStreamingResponse(self._client.video_to_video)

    @cached_property
    def video_to_audio(self) -> video_to_audio.VideoToAudioResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_audio import VideoToAudioResourceWithStreamingResponse

        return VideoToAudioResourceWithStreamingResponse(self._client.video_to_audio)

    @cached_property
    def video_to_hdr(self) -> video_to_hdr.VideoToHdrResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_hdr import VideoToHdrResourceWithStreamingResponse

        return VideoToHdrResourceWithStreamingResponse(self._client.video_to_hdr)

    @cached_property
    def text_to_video(self) -> text_to_video.TextToVideoResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_video import TextToVideoResourceWithStreamingResponse

        return TextToVideoResourceWithStreamingResponse(self._client.text_to_video)

    @cached_property
    def text_to_image(self) -> text_to_image.TextToImageResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_image import TextToImageResourceWithStreamingResponse

        return TextToImageResourceWithStreamingResponse(self._client.text_to_image)

    @cached_property
    def image_to_vector(self) -> image_to_vector.ImageToVectorResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_vector import ImageToVectorResourceWithStreamingResponse

        return ImageToVectorResourceWithStreamingResponse(self._client.image_to_vector)

    @cached_property
    def text_to_music(self) -> text_to_music.TextToMusicResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_music import TextToMusicResourceWithStreamingResponse

        return TextToMusicResourceWithStreamingResponse(self._client.text_to_music)

    @cached_property
    def text_to_mesh(self) -> text_to_mesh.TextToMeshResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_mesh import TextToMeshResourceWithStreamingResponse

        return TextToMeshResourceWithStreamingResponse(self._client.text_to_mesh)

    @cached_property
    def image_to_mesh(self) -> image_to_mesh.ImageToMeshResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_mesh import ImageToMeshResourceWithStreamingResponse

        return ImageToMeshResourceWithStreamingResponse(self._client.image_to_mesh)

    @cached_property
    def character_performance(self) -> character_performance.CharacterPerformanceResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.character_performance import CharacterPerformanceResourceWithStreamingResponse

        return CharacterPerformanceResourceWithStreamingResponse(self._client.character_performance)

    @cached_property
    def text_to_speech(self) -> text_to_speech.TextToSpeechResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_speech import TextToSpeechResourceWithStreamingResponse

        return TextToSpeechResourceWithStreamingResponse(self._client.text_to_speech)

    @cached_property
    def sound_effect(self) -> sound_effect.SoundEffectResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.sound_effect import SoundEffectResourceWithStreamingResponse

        return SoundEffectResourceWithStreamingResponse(self._client.sound_effect)

    @cached_property
    def voice_isolation(self) -> voice_isolation.VoiceIsolationResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_isolation import VoiceIsolationResourceWithStreamingResponse

        return VoiceIsolationResourceWithStreamingResponse(self._client.voice_isolation)

    @cached_property
    def voice_dubbing(self) -> voice_dubbing.VoiceDubbingResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_dubbing import VoiceDubbingResourceWithStreamingResponse

        return VoiceDubbingResourceWithStreamingResponse(self._client.voice_dubbing)

    @cached_property
    def speech_to_speech(self) -> speech_to_speech.SpeechToSpeechResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.speech_to_speech import SpeechToSpeechResourceWithStreamingResponse

        return SpeechToSpeechResourceWithStreamingResponse(self._client.speech_to_speech)

    @cached_property
    def image_upscale(self) -> image_upscale.ImageUpscaleResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_upscale import ImageUpscaleResourceWithStreamingResponse

        return ImageUpscaleResourceWithStreamingResponse(self._client.image_upscale)

    @cached_property
    def video_upscale(self) -> video_upscale.VideoUpscaleResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_upscale import VideoUpscaleResourceWithStreamingResponse

        return VideoUpscaleResourceWithStreamingResponse(self._client.video_upscale)

    @cached_property
    def generate(self) -> generate.GenerateResourceWithStreamingResponse:
        from .resources.generate import GenerateResourceWithStreamingResponse

        return GenerateResourceWithStreamingResponse(self._client.generate)

    @cached_property
    def routers(self) -> routers.RoutersResourceWithStreamingResponse:
        from .resources.routers import RoutersResourceWithStreamingResponse

        return RoutersResourceWithStreamingResponse(self._client.routers)

    @cached_property
    def organization(self) -> organization.OrganizationResourceWithStreamingResponse:
        from .resources.organization import OrganizationResourceWithStreamingResponse

        return OrganizationResourceWithStreamingResponse(self._client.organization)

    @cached_property
    def avatars(self) -> avatars.AvatarsResourceWithStreamingResponse:
        from .resources.avatars import AvatarsResourceWithStreamingResponse

        return AvatarsResourceWithStreamingResponse(self._client.avatars)

    @cached_property
    def avatar_conversations(self) -> avatar_conversations.AvatarConversationsResourceWithStreamingResponse:
        from .resources.avatar_conversations import AvatarConversationsResourceWithStreamingResponse

        return AvatarConversationsResourceWithStreamingResponse(self._client.avatar_conversations)

    @cached_property
    def avatar_videos(self) -> avatar_videos.AvatarVideosResourceWithStreamingResponse:
        from .resources.avatar_videos import AvatarVideosResourceWithStreamingResponse

        return AvatarVideosResourceWithStreamingResponse(self._client.avatar_videos)

    @cached_property
    def documents(self) -> documents.DocumentsResourceWithStreamingResponse:
        from .resources.documents import DocumentsResourceWithStreamingResponse

        return DocumentsResourceWithStreamingResponse(self._client.documents)

    @cached_property
    def realtime_sessions(self) -> realtime_sessions.RealtimeSessionsResourceWithStreamingResponse:
        from .resources.realtime_sessions import RealtimeSessionsResourceWithStreamingResponse

        return RealtimeSessionsResourceWithStreamingResponse(self._client.realtime_sessions)

    @cached_property
    def recipes(self) -> recipes.RecipesResourceWithStreamingResponse:
        from .resources.recipes import RecipesResourceWithStreamingResponse

        return RecipesResourceWithStreamingResponse(self._client.recipes)

    @cached_property
    def voices(self) -> voices.VoicesResourceWithStreamingResponse:
        from .resources.voices import VoicesResourceWithStreamingResponse

        return VoicesResourceWithStreamingResponse(self._client.voices)

    @cached_property
    def workflows(self) -> workflows.WorkflowsResourceWithStreamingResponse:
        from .resources.workflows import WorkflowsResourceWithStreamingResponse

        return WorkflowsResourceWithStreamingResponse(self._client.workflows)

    @cached_property
    def model_catalog(self) -> model_catalog.ModelCatalogResourceWithStreamingResponse:
        from .resources.model_catalog import ModelCatalogResourceWithStreamingResponse

        return ModelCatalogResourceWithStreamingResponse(self._client.model_catalog)

    @cached_property
    def workflow_invocations(self) -> workflow_invocations.WorkflowInvocationsResourceWithStreamingResponse:
        from .resources.workflow_invocations import WorkflowInvocationsResourceWithStreamingResponse

        return WorkflowInvocationsResourceWithStreamingResponse(self._client.workflow_invocations)


class AsyncRunwayMLWithStreamedResponse:
    _client: AsyncRunwayML

    def __init__(self, client: AsyncRunwayML) -> None:
        self._client = client

    @cached_property
    def tasks(self) -> tasks.AsyncTasksResourceWithStreamingResponse:
        """Endpoints for managing tasks that have been submitted."""
        from .resources.tasks import AsyncTasksResourceWithStreamingResponse

        return AsyncTasksResourceWithStreamingResponse(self._client.tasks)

    @cached_property
    def uploads(self) -> uploads.AsyncUploadsResourceWithStreamingResponse:
        from .resources.uploads import AsyncUploadsResourceWithStreamingResponse

        return AsyncUploadsResourceWithStreamingResponse(self._client.uploads)

    @cached_property
    def image_to_video(self) -> image_to_video.AsyncImageToVideoResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_video import AsyncImageToVideoResourceWithStreamingResponse

        return AsyncImageToVideoResourceWithStreamingResponse(self._client.image_to_video)

    @cached_property
    def video_to_video(self) -> video_to_video.AsyncVideoToVideoResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_video import AsyncVideoToVideoResourceWithStreamingResponse

        return AsyncVideoToVideoResourceWithStreamingResponse(self._client.video_to_video)

    @cached_property
    def video_to_audio(self) -> video_to_audio.AsyncVideoToAudioResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_audio import AsyncVideoToAudioResourceWithStreamingResponse

        return AsyncVideoToAudioResourceWithStreamingResponse(self._client.video_to_audio)

    @cached_property
    def video_to_hdr(self) -> video_to_hdr.AsyncVideoToHdrResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_to_hdr import AsyncVideoToHdrResourceWithStreamingResponse

        return AsyncVideoToHdrResourceWithStreamingResponse(self._client.video_to_hdr)

    @cached_property
    def text_to_video(self) -> text_to_video.AsyncTextToVideoResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_video import AsyncTextToVideoResourceWithStreamingResponse

        return AsyncTextToVideoResourceWithStreamingResponse(self._client.text_to_video)

    @cached_property
    def text_to_image(self) -> text_to_image.AsyncTextToImageResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_image import AsyncTextToImageResourceWithStreamingResponse

        return AsyncTextToImageResourceWithStreamingResponse(self._client.text_to_image)

    @cached_property
    def image_to_vector(self) -> image_to_vector.AsyncImageToVectorResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_vector import AsyncImageToVectorResourceWithStreamingResponse

        return AsyncImageToVectorResourceWithStreamingResponse(self._client.image_to_vector)

    @cached_property
    def text_to_music(self) -> text_to_music.AsyncTextToMusicResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_music import AsyncTextToMusicResourceWithStreamingResponse

        return AsyncTextToMusicResourceWithStreamingResponse(self._client.text_to_music)

    @cached_property
    def text_to_mesh(self) -> text_to_mesh.AsyncTextToMeshResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_mesh import AsyncTextToMeshResourceWithStreamingResponse

        return AsyncTextToMeshResourceWithStreamingResponse(self._client.text_to_mesh)

    @cached_property
    def image_to_mesh(self) -> image_to_mesh.AsyncImageToMeshResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_to_mesh import AsyncImageToMeshResourceWithStreamingResponse

        return AsyncImageToMeshResourceWithStreamingResponse(self._client.image_to_mesh)

    @cached_property
    def character_performance(self) -> character_performance.AsyncCharacterPerformanceResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.character_performance import AsyncCharacterPerformanceResourceWithStreamingResponse

        return AsyncCharacterPerformanceResourceWithStreamingResponse(self._client.character_performance)

    @cached_property
    def text_to_speech(self) -> text_to_speech.AsyncTextToSpeechResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.text_to_speech import AsyncTextToSpeechResourceWithStreamingResponse

        return AsyncTextToSpeechResourceWithStreamingResponse(self._client.text_to_speech)

    @cached_property
    def sound_effect(self) -> sound_effect.AsyncSoundEffectResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.sound_effect import AsyncSoundEffectResourceWithStreamingResponse

        return AsyncSoundEffectResourceWithStreamingResponse(self._client.sound_effect)

    @cached_property
    def voice_isolation(self) -> voice_isolation.AsyncVoiceIsolationResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_isolation import AsyncVoiceIsolationResourceWithStreamingResponse

        return AsyncVoiceIsolationResourceWithStreamingResponse(self._client.voice_isolation)

    @cached_property
    def voice_dubbing(self) -> voice_dubbing.AsyncVoiceDubbingResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.voice_dubbing import AsyncVoiceDubbingResourceWithStreamingResponse

        return AsyncVoiceDubbingResourceWithStreamingResponse(self._client.voice_dubbing)

    @cached_property
    def speech_to_speech(self) -> speech_to_speech.AsyncSpeechToSpeechResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.speech_to_speech import AsyncSpeechToSpeechResourceWithStreamingResponse

        return AsyncSpeechToSpeechResourceWithStreamingResponse(self._client.speech_to_speech)

    @cached_property
    def image_upscale(self) -> image_upscale.AsyncImageUpscaleResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.image_upscale import AsyncImageUpscaleResourceWithStreamingResponse

        return AsyncImageUpscaleResourceWithStreamingResponse(self._client.image_upscale)

    @cached_property
    def video_upscale(self) -> video_upscale.AsyncVideoUpscaleResourceWithStreamingResponse:
        """These endpoints all kick off tasks to create generations."""
        from .resources.video_upscale import AsyncVideoUpscaleResourceWithStreamingResponse

        return AsyncVideoUpscaleResourceWithStreamingResponse(self._client.video_upscale)

    @cached_property
    def generate(self) -> generate.AsyncGenerateResourceWithStreamingResponse:
        from .resources.generate import AsyncGenerateResourceWithStreamingResponse

        return AsyncGenerateResourceWithStreamingResponse(self._client.generate)

    @cached_property
    def routers(self) -> routers.AsyncRoutersResourceWithStreamingResponse:
        from .resources.routers import AsyncRoutersResourceWithStreamingResponse

        return AsyncRoutersResourceWithStreamingResponse(self._client.routers)

    @cached_property
    def organization(self) -> organization.AsyncOrganizationResourceWithStreamingResponse:
        from .resources.organization import AsyncOrganizationResourceWithStreamingResponse

        return AsyncOrganizationResourceWithStreamingResponse(self._client.organization)

    @cached_property
    def avatars(self) -> avatars.AsyncAvatarsResourceWithStreamingResponse:
        from .resources.avatars import AsyncAvatarsResourceWithStreamingResponse

        return AsyncAvatarsResourceWithStreamingResponse(self._client.avatars)

    @cached_property
    def avatar_conversations(self) -> avatar_conversations.AsyncAvatarConversationsResourceWithStreamingResponse:
        from .resources.avatar_conversations import AsyncAvatarConversationsResourceWithStreamingResponse

        return AsyncAvatarConversationsResourceWithStreamingResponse(self._client.avatar_conversations)

    @cached_property
    def avatar_videos(self) -> avatar_videos.AsyncAvatarVideosResourceWithStreamingResponse:
        from .resources.avatar_videos import AsyncAvatarVideosResourceWithStreamingResponse

        return AsyncAvatarVideosResourceWithStreamingResponse(self._client.avatar_videos)

    @cached_property
    def documents(self) -> documents.AsyncDocumentsResourceWithStreamingResponse:
        from .resources.documents import AsyncDocumentsResourceWithStreamingResponse

        return AsyncDocumentsResourceWithStreamingResponse(self._client.documents)

    @cached_property
    def realtime_sessions(self) -> realtime_sessions.AsyncRealtimeSessionsResourceWithStreamingResponse:
        from .resources.realtime_sessions import AsyncRealtimeSessionsResourceWithStreamingResponse

        return AsyncRealtimeSessionsResourceWithStreamingResponse(self._client.realtime_sessions)

    @cached_property
    def recipes(self) -> recipes.AsyncRecipesResourceWithStreamingResponse:
        from .resources.recipes import AsyncRecipesResourceWithStreamingResponse

        return AsyncRecipesResourceWithStreamingResponse(self._client.recipes)

    @cached_property
    def voices(self) -> voices.AsyncVoicesResourceWithStreamingResponse:
        from .resources.voices import AsyncVoicesResourceWithStreamingResponse

        return AsyncVoicesResourceWithStreamingResponse(self._client.voices)

    @cached_property
    def workflows(self) -> workflows.AsyncWorkflowsResourceWithStreamingResponse:
        from .resources.workflows import AsyncWorkflowsResourceWithStreamingResponse

        return AsyncWorkflowsResourceWithStreamingResponse(self._client.workflows)

    @cached_property
    def model_catalog(self) -> model_catalog.AsyncModelCatalogResourceWithStreamingResponse:
        from .resources.model_catalog import AsyncModelCatalogResourceWithStreamingResponse

        return AsyncModelCatalogResourceWithStreamingResponse(self._client.model_catalog)

    @cached_property
    def workflow_invocations(self) -> workflow_invocations.AsyncWorkflowInvocationsResourceWithStreamingResponse:
        from .resources.workflow_invocations import AsyncWorkflowInvocationsResourceWithStreamingResponse

        return AsyncWorkflowInvocationsResourceWithStreamingResponse(self._client.workflow_invocations)


Client = RunwayML

AsyncClient = AsyncRunwayML
