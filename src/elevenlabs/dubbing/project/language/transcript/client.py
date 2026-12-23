from typing import Any, Optional, cast as _typing_cast, Dict, List, Union
from .....services.utils.validator import Validator
from .....services.utils.base_service import BaseService
from .....types.utils.sentinel import SENTINEL
from .....types.utils.cast_models import cast_models
from .....types.utils.base_model import construct_lenient
from .....types.utils.base_model import build_request_model
from .....types import (
    BodyRegenerateDubbingTargetV1DubbingProjectProjectIdLanguageLanguageIdTranscriptRegeneratePost,
    DubbingBulkTargetSegmentUpdateRequest,
    DubbingBulkTargetSegmentUpdateResponse,
    DubbingRegenerateResponse,
    DubbingTargetSegmentUpdateRequest,
    DubbingTargetSegmentUpdateResponse,
    DubbingTargetTranscriptResponse,
    HttpValidationError,
)
from .....net.transport.serializer import Serializer
from .....net.transport.http_response import HttpResponse
from .....net.sdk_config import should_validate_response
from .....net.sdk_config import SdkConfig
from .....net.environment.environment import ElevenLabsEnvironment
from .....core.request_options import RequestOptions
from .....services.async_.utils.to_async import to_async
from typing import Awaitable


class TranscriptClient(BaseService):
    """
    Fern-style resource client for TranscriptClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}
        self._update_segment_config: SdkConfig = {}
        self._update_segments_config: SdkConfig = {}
        self._regenerate_config: SdkConfig = {}

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_update_segment_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update_segment.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_segment_config = config
        return self

    def set_update_segments_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update_segments.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_segments_config = config
        return self

    def set_regenerate_config(self, config: SdkConfig):
        """
        Sets method-level configuration for regenerate.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._regenerate_config = config
        return self

    @property
    def with_raw_response(self) -> "RawTranscriptClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawTranscriptClient(self)

    @cast_models
    def get(
        self,
        project_id: str,
        language_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> DubbingTargetTranscriptResponse:
        """
        A language target's transcript: source segments with their translations. Available once the target has produced an output. Returns a conflict while the target is still on its first dub, since it has no translations to return yet.

        Parameters
        ----------
        project_id : str
            Identifier of the dubbing project.

        language_id : str
            Identifier of the language target.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DubbingTargetTranscriptResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.dubbing.project.language.transcript.get(
            project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
            language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
        )
        """

        Validator(str).validate(project_id, "project_id")
        Validator(str).validate(language_id, "language_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/dubbing/project/{{project_id}}/language/{{language_id}}/transcript",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("project_id", project_id)
            .add_path("language_id", language_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            DubbingTargetTranscriptResponse,
            (
                None
                if response in (b"", "")
                else (
                    DubbingTargetTranscriptResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(DubbingTargetTranscriptResponse, response)
                )
            ),
        )

    @cast_models
    def update_segment(
        self,
        project_id: str,
        language_id: str,
        segment_id: str,
        *,
        request: DubbingTargetSegmentUpdateRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> DubbingTargetSegmentUpdateResponse:
        """
        Enterprise only. Edit a segment's translation for a language target. Omitted fields are left unchanged; an explicit null clears the field. Bumps the target's `revision` and marks it `stale` if it had already completed. The source transcript and the project's other languages are untouched, and no audio changes until you regenerate the target.

        Parameters
        ----------
        project_id : str
            Identifier of the dubbing project.

        language_id : str
            Identifier of the language target.

        segment_id : str
            Identifier of the segment to edit.

        request : DubbingTargetSegmentUpdateRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DubbingTargetSegmentUpdateResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import DubbingTargetSegmentUpdateRequest

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.dubbing.project.language.transcript.update_segment(
            project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
            language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
            segment_id="0199a3f0-1c2d-7abc-8def-0123456789ab",
            request=DubbingTargetSegmentUpdateRequest(
                translation="Bienvenido a nuestra última demostración de producto."
            ),
        )
        """

        Validator(str).validate(project_id, "project_id")
        Validator(str).validate(language_id, "language_id")
        Validator(str).validate(segment_id, "segment_id")

        resolved_config = self._get_resolved_config(
            self._update_segment_config, request_options
        )

        request_body = request
        Validator(DubbingTargetSegmentUpdateRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/dubbing/project/{{project_id}}/language/{{language_id}}/transcript/segment/{{segment_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("project_id", project_id)
            .add_path("language_id", language_id)
            .add_path("segment_id", segment_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            DubbingTargetSegmentUpdateResponse,
            (
                None
                if response in (b"", "")
                else (
                    DubbingTargetSegmentUpdateResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(DubbingTargetSegmentUpdateResponse, response)
                )
            ),
        )

    @cast_models
    def update_segments(
        self,
        project_id: str,
        language_id: str,
        *,
        segments: Dict[str, DubbingTargetSegmentUpdateRequest],
        request_options: Optional[RequestOptions] = None,
    ) -> DubbingBulkTargetSegmentUpdateResponse:
        """
        Enterprise only. Edit several segments' translations for a language target in one atomic request: every edit applies or none does. Bumps the target's `revision` and marks it `stale` if it had already completed. The source transcript and the project's other languages are untouched, and no audio changes until you regenerate the target.

        Parameters
        ----------
        project_id : str
            Identifier of the dubbing project.

        language_id : str
            Identifier of the language target.

        segments : typing.Dict[str, DubbingTargetSegmentUpdateRequest]
            Map of segment ID to the translation edit to apply to that segment. At least one entry and at most 500.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DubbingBulkTargetSegmentUpdateResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.dubbing.project.language.transcript.update_segments(
            project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
            language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
            segments={
                "0199a3f0-1c2d-7abc-8def-0123456789ab": {
                    "translation": "Bienvenido a nuestra última demostración de producto."
                },
                "0199a3f0-3e4f-7abc-8def-0123456789cd": {
                    "translation": "Empecemos."
                }
            },
        )
        """

        Validator(str).validate(project_id, "project_id")
        Validator(str).validate(language_id, "language_id")

        resolved_config = self._get_resolved_config(
            self._update_segments_config, request_options
        )

        request_body = build_request_model(
            DubbingBulkTargetSegmentUpdateRequest, segments=segments
        )
        Validator(DubbingBulkTargetSegmentUpdateRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/dubbing/project/{{project_id}}/language/{{language_id}}/transcript/segments",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("project_id", project_id)
            .add_path("language_id", language_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            DubbingBulkTargetSegmentUpdateResponse,
            (
                None
                if response in (b"", "")
                else (
                    DubbingBulkTargetSegmentUpdateResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        DubbingBulkTargetSegmentUpdateResponse, response
                    )
                )
            ),
        )

    @cast_models
    def regenerate(
        self,
        project_id: str,
        language_id: str,
        *,
        segment_ids: Union[List[str], None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> DubbingRegenerateResponse:
        """
        Enterprise only. Re-dub a target from its edited transcript, re-synthesizing only the edited regions plus any segments named in `segment_ids` (charged like a generation, less the free-regeneration allowance). Name unedited segments in `segment_ids` to get a fresh take of them. Accepted asynchronously: the target returns to `processing` and sends a `dubbing_language_completed` event to the project's `webhook_ids` when the re-dub lands, carrying the new output URLs. Returns a conflict when the target has no edits to apply and no `segment_ids` are given — nothing is dispatched and nothing is charged.

        Parameters
        ----------
        project_id : str
            Identifier of the dubbing project.

        language_id : str
            Identifier of the language target.

        segment_ids : typing.Optional[typing.Sequence[str]]
            Segments to re-dub even though they have not been edited, for a fresh take. Billed like edited segments. Edited segments are re-dubbed either way.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DubbingRegenerateResponse
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.dubbing.project.language.transcript.regenerate(
            project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
            language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
            segment_ids=[
                "0199a3f0-3e4f-7abc-8def-0123456789cd"
            ],
        )
        """

        Validator(str).validate(project_id, "project_id")
        Validator(str).validate(language_id, "language_id")

        resolved_config = self._get_resolved_config(
            self._regenerate_config, request_options
        )

        request_body = build_request_model(
            BodyRegenerateDubbingTargetV1DubbingProjectProjectIdLanguageLanguageIdTranscriptRegeneratePost,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"segment_ids": segment_ids}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(
            BodyRegenerateDubbingTargetV1DubbingProjectProjectIdLanguageLanguageIdTranscriptRegeneratePost
        ).is_optional().validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/dubbing/project/{{project_id}}/language/{{language_id}}/transcript/regenerate",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("project_id", project_id)
            .add_path("language_id", language_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            DubbingRegenerateResponse,
            (
                None
                if response in (b"", "")
                else (
                    DubbingRegenerateResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(DubbingRegenerateResponse, response)
                )
            ),
        )


class RawTranscriptClient:
    """
    Raw-response client for TranscriptClient.

    Each method delegates to the matching :class:`TranscriptClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: TranscriptClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self,
        project_id: str,
        language_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DubbingTargetTranscriptResponse]:
        data = TranscriptClient.get(
            self._client, project_id, language_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update_segment(
        self,
        project_id: str,
        language_id: str,
        segment_id: str,
        *,
        request: DubbingTargetSegmentUpdateRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DubbingTargetSegmentUpdateResponse]:
        data = TranscriptClient.update_segment(
            self._client,
            project_id,
            language_id,
            segment_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update_segments(
        self,
        project_id: str,
        language_id: str,
        *,
        segments: Dict[str, DubbingTargetSegmentUpdateRequest],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DubbingBulkTargetSegmentUpdateResponse]:
        data = TranscriptClient.update_segments(
            self._client,
            project_id,
            language_id,
            segments=segments,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def regenerate(
        self,
        project_id: str,
        language_id: str,
        *,
        segment_ids: Union[List[str], None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DubbingRegenerateResponse]:
        data = TranscriptClient.regenerate(
            self._client,
            project_id,
            language_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"segment_ids": segment_ids}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncTranscriptClient(TranscriptClient):
    """
    Async wrapper for TranscriptClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawTranscriptClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTranscriptClient(self)

    def get(  # type: ignore[override]
        self,
        project_id: str,
        language_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[DubbingTargetTranscriptResponse]:
        """
        A language target's transcript: source segments with their translations. Available once the target has produced an output. Returns a conflict while the target is still on its first dub, since it has no translations to return yet.

        Parameters
        ----------
        project_id : str
            Identifier of the dubbing project.

        language_id : str
            Identifier of the language target.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DubbingTargetTranscriptResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.dubbing.project.language.transcript.get(
                project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
                language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            project_id, language_id, request_options=request_options
        )

    def update_segment(  # type: ignore[override]
        self,
        project_id: str,
        language_id: str,
        segment_id: str,
        *,
        request: DubbingTargetSegmentUpdateRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[DubbingTargetSegmentUpdateResponse]:
        """
        Enterprise only. Edit a segment's translation for a language target. Omitted fields are left unchanged; an explicit null clears the field. Bumps the target's `revision` and marks it `stale` if it had already completed. The source transcript and the project's other languages are untouched, and no audio changes until you regenerate the target.

        Parameters
        ----------
        project_id : str
            Identifier of the dubbing project.

        language_id : str
            Identifier of the language target.

        segment_id : str
            Identifier of the segment to edit.

        request : DubbingTargetSegmentUpdateRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DubbingTargetSegmentUpdateResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment
        from elevenlabs.types import DubbingTargetSegmentUpdateRequest

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.dubbing.project.language.transcript.update_segment(
                project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
                language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
                segment_id="0199a3f0-1c2d-7abc-8def-0123456789ab",
                request=DubbingTargetSegmentUpdateRequest(
                    translation="Bienvenido a nuestra última demostración de producto."
                ),
            )


        asyncio.run(main())
        """
        return to_async(super().update_segment)(
            project_id,
            language_id,
            segment_id,
            request=request,
            request_options=request_options,
        )

    def update_segments(  # type: ignore[override]
        self,
        project_id: str,
        language_id: str,
        *,
        segments: Dict[str, DubbingTargetSegmentUpdateRequest],
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[DubbingBulkTargetSegmentUpdateResponse]:
        """
        Enterprise only. Edit several segments' translations for a language target in one atomic request: every edit applies or none does. Bumps the target's `revision` and marks it `stale` if it had already completed. The source transcript and the project's other languages are untouched, and no audio changes until you regenerate the target.

        Parameters
        ----------
        project_id : str
            Identifier of the dubbing project.

        language_id : str
            Identifier of the language target.

        segments : typing.Dict[str, DubbingTargetSegmentUpdateRequest]
            Map of segment ID to the translation edit to apply to that segment. At least one entry and at most 500.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DubbingBulkTargetSegmentUpdateResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.dubbing.project.language.transcript.update_segments(
                project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
                language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
                segments={
                    "0199a3f0-1c2d-7abc-8def-0123456789ab": {
                        "translation": "Bienvenido a nuestra última demostración de producto."
                    },
                    "0199a3f0-3e4f-7abc-8def-0123456789cd": {
                        "translation": "Empecemos."
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().update_segments)(
            project_id, language_id, segments=segments, request_options=request_options
        )

    def regenerate(  # type: ignore[override]
        self,
        project_id: str,
        language_id: str,
        *,
        segment_ids: Union[List[str], None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[DubbingRegenerateResponse]:
        """
        Enterprise only. Re-dub a target from its edited transcript, re-synthesizing only the edited regions plus any segments named in `segment_ids` (charged like a generation, less the free-regeneration allowance). Name unedited segments in `segment_ids` to get a fresh take of them. Accepted asynchronously: the target returns to `processing` and sends a `dubbing_language_completed` event to the project's `webhook_ids` when the re-dub lands, carrying the new output URLs. Returns a conflict when the target has no edits to apply and no `segment_ids` are given — nothing is dispatched and nothing is charged.

        Parameters
        ----------
        project_id : str
            Identifier of the dubbing project.

        language_id : str
            Identifier of the language target.

        segment_ids : typing.Optional[typing.Sequence[str]]
            Segments to re-dub even though they have not been edited, for a fresh take. Billed like edited segments. Edited segments are re-dubbed either way.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DubbingRegenerateResponse
            Successful Response

        Examples
        --------
        import asyncio

        from elevenlabs import AsyncElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = AsyncElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.dubbing.project.language.transcript.regenerate(
                project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
                language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
                segment_ids=[
                    "0199a3f0-3e4f-7abc-8def-0123456789cd"
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().regenerate)(
            project_id,
            language_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"segment_ids": segment_ids}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawTranscriptClient:
    """
    Async raw-response client for AsyncTranscriptClient.
    """

    def __init__(self, client: AsyncTranscriptClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self,
        project_id: str,
        language_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DubbingTargetTranscriptResponse]:
        data = await AsyncTranscriptClient.get(
            self._client, project_id, language_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update_segment(
        self,
        project_id: str,
        language_id: str,
        segment_id: str,
        *,
        request: DubbingTargetSegmentUpdateRequest,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DubbingTargetSegmentUpdateResponse]:
        data = await AsyncTranscriptClient.update_segment(
            self._client,
            project_id,
            language_id,
            segment_id,
            request=request,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update_segments(
        self,
        project_id: str,
        language_id: str,
        *,
        segments: Dict[str, DubbingTargetSegmentUpdateRequest],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DubbingBulkTargetSegmentUpdateResponse]:
        data = await AsyncTranscriptClient.update_segments(
            self._client,
            project_id,
            language_id,
            segments=segments,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def regenerate(
        self,
        project_id: str,
        language_id: str,
        *,
        segment_ids: Union[List[str], None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DubbingRegenerateResponse]:
        data = await AsyncTranscriptClient.regenerate(
            self._client,
            project_id,
            language_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"segment_ids": segment_ids}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
