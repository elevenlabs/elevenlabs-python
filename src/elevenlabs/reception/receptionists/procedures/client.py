from typing import Any, Optional, cast as _typing_cast, List, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    HttpValidationError,
    ReceptionCreateProcedureRequest,
    ReceptionProcedure,
    ReceptionProcedureResponse,
    ReceptionUpdateProcedureRequest,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class ProceduresClient(BaseService):
    """
    Fern-style resource client for ProceduresClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_config = config
        return self

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    @property
    def with_raw_response(self) -> "RawProceduresClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawProceduresClient(self)

    @cast_models
    def list(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> List[ReceptionProcedureResponse]:
        """
        List the procedures (SOPs) on the named receptionist, with the tools each one is missing.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionProcedureResponse]
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.procedures.list(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}/procedures",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("agent_id", agent_id)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[ReceptionProcedureResponse],
            (
                [
                    ReceptionProcedureResponse.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[ReceptionProcedureResponse],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def create(
        self,
        agent_id: str,
        *,
        name: str,
        trigger: str,
        xi_workspace_id: str,
        body: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionProcedure:
        """
        Add a procedure (SOP) to the named receptionist.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        name : str

        trigger : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        body : typing.Optional[str]
            Step-by-step instructions, as markdown.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionProcedure
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.procedures.create(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            name="cillum com",
            trigger="officia et dolo",
            body="1. Ask for the caller's name and order number.\\n2. Look up the order and read back its status.",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            ReceptionCreateProcedureRequest,
            name=name,
            trigger=trigger,
            **dict[str, Any](
                {k: v for k, v in {"body": body}.items() if v is not SENTINEL}
            ),
        )
        Validator(ReceptionCreateProcedureRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}/procedures",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("agent_id", agent_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionProcedure,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionProcedure.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionProcedure, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        agent_id: str,
        procedure_id: str,
        *,
        name: str,
        trigger: str,
        xi_workspace_id: str,
        body: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReceptionProcedure:
        """
        Replace an existing procedure on the named receptionist. Send every field: an omitted `body` resets to empty.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        procedure_id : str
            ID of the procedure. Returned when you add one; list them with `GET /v1/reception/customer-facing-agents/{agent_id}/procedures`.

        name : str

        trigger : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        body : typing.Optional[str]
            Step-by-step instructions, as markdown.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionProcedure
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.procedures.update(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            procedure_id="agtprc_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            name="enim qu",
            trigger="est dolore ad o",
            body="1. Ask for the caller's name and order number.\\n2. Look up the order and read back its status.",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(procedure_id, "procedure_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReceptionUpdateProcedureRequest,
            name=name,
            trigger=trigger,
            **dict[str, Any](
                {k: v for k, v in {"body": body}.items() if v is not SENTINEL}
            ),
        )
        Validator(ReceptionUpdateProcedureRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}/procedures/{{procedure_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("agent_id", agent_id)
            .add_path("procedure_id", procedure_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReceptionProcedure,
            (
                None
                if response in (b"", "")
                else (
                    ReceptionProcedure.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReceptionProcedure, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        agent_id: str,
        procedure_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Delete a procedure from the named receptionist.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        procedure_id : str
            ID of the procedure. Returned when you add one; list them with `GET /v1/reception/customer-facing-agents/{agent_id}/procedures`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        dict
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.procedures.delete(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            procedure_id="agtprc_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(procedure_id, "procedure_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}/procedures/{{procedure_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("agent_id", agent_id)
            .add_path("procedure_id", procedure_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)


class RawProceduresClient:
    """
    Raw-response client for ProceduresClient.

    Each method delegates to the matching :class:`ProceduresClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ProceduresClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[ReceptionProcedureResponse]]:
        data = ProceduresClient.list(
            self._client,
            agent_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        agent_id: str,
        *,
        name: str,
        trigger: str,
        xi_workspace_id: str,
        body: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProcedure]:
        data = ProceduresClient.create(
            self._client,
            agent_id,
            name=name,
            trigger=trigger,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"body": body}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        agent_id: str,
        procedure_id: str,
        *,
        name: str,
        trigger: str,
        xi_workspace_id: str,
        body: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProcedure]:
        data = ProceduresClient.update(
            self._client,
            agent_id,
            procedure_id,
            name=name,
            trigger=trigger,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"body": body}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        agent_id: str,
        procedure_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = ProceduresClient.delete(
            self._client,
            agent_id,
            procedure_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncProceduresClient(ProceduresClient):
    """
    Async wrapper for ProceduresClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawProceduresClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawProceduresClient(self)

    def list(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[List[ReceptionProcedureResponse]]:
        """
        List the procedures (SOPs) on the named receptionist, with the tools each one is missing.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReceptionProcedureResponse]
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
            await client.reception.receptionists.procedures.list(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            agent_id, xi_workspace_id=xi_workspace_id, request_options=request_options
        )

    def create(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        name: str,
        trigger: str,
        xi_workspace_id: str,
        body: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionProcedure]:
        """
        Add a procedure (SOP) to the named receptionist.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        name : str

        trigger : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        body : typing.Optional[str]
            Step-by-step instructions, as markdown.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionProcedure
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
            await client.reception.receptionists.procedures.create(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                name="cillum com",
                trigger="officia et dolo",
                body="1. Ask for the caller's name and order number.\\n2. Look up the order and read back its status.",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            agent_id,
            name=name,
            trigger=trigger,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"body": body}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def update(  # type: ignore[override]
        self,
        agent_id: str,
        procedure_id: str,
        *,
        name: str,
        trigger: str,
        xi_workspace_id: str,
        body: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReceptionProcedure]:
        """
        Replace an existing procedure on the named receptionist. Send every field: an omitted `body` resets to empty.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        procedure_id : str
            ID of the procedure. Returned when you add one; list them with `GET /v1/reception/customer-facing-agents/{agent_id}/procedures`.

        name : str

        trigger : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        body : typing.Optional[str]
            Step-by-step instructions, as markdown.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReceptionProcedure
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
            await client.reception.receptionists.procedures.update(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                procedure_id="agtprc_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                name="enim qu",
                trigger="est dolore ad o",
                body="1. Ask for the caller's name and order number.\\n2. Look up the order and read back its status.",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            agent_id,
            procedure_id,
            name=name,
            trigger=trigger,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"body": body}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self,
        agent_id: str,
        procedure_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Delete a procedure from the named receptionist.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        procedure_id : str
            ID of the procedure. Returned when you add one; list them with `GET /v1/reception/customer-facing-agents/{agent_id}/procedures`.

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        dict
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
            await client.reception.receptionists.procedures.delete(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                procedure_id="agtprc_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            agent_id,
            procedure_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )


class AsyncRawProceduresClient:
    """
    Async raw-response client for AsyncProceduresClient.
    """

    def __init__(self, client: AsyncProceduresClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        agent_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[ReceptionProcedureResponse]]:
        data = await AsyncProceduresClient.list(
            self._client,
            agent_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        agent_id: str,
        *,
        name: str,
        trigger: str,
        xi_workspace_id: str,
        body: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProcedure]:
        data = await AsyncProceduresClient.create(
            self._client,
            agent_id,
            name=name,
            trigger=trigger,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"body": body}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        agent_id: str,
        procedure_id: str,
        *,
        name: str,
        trigger: str,
        xi_workspace_id: str,
        body: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReceptionProcedure]:
        data = await AsyncProceduresClient.update(
            self._client,
            agent_id,
            procedure_id,
            name=name,
            trigger=trigger,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"body": body}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        agent_id: str,
        procedure_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncProceduresClient.delete(
            self._client,
            agent_id,
            procedure_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
