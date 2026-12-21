from typing import Any, Optional, cast as _typing_cast, Union
from ....services.utils.validator import Validator
from ....services.utils.base_service import BaseService
from ....types.utils.sentinel import SENTINEL
from ....types.utils.cast_models import cast_models
from ....types.utils.base_model import construct_lenient
from ....types.utils.base_model import build_request_model
from ....types import (
    AgentRule,
    HttpValidationError,
    ReceptionCreateAgentRuleRequest,
    ReceptionUpdateAgentRuleRequest,
    RulePriority,
)
from ....net.transport.serializer import Serializer
from ....net.transport.http_response import HttpResponse
from ....net.sdk_config import should_validate_response
from ....net.sdk_config import SdkConfig
from ....net.environment.environment import ElevenLabsEnvironment
from ....core.request_options import RequestOptions
from ....services.async_.utils.to_async import to_async
from typing import Awaitable


class RulesClient(BaseService):
    """
    Fern-style resource client for RulesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._create_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}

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
    def with_raw_response(self) -> "RawRulesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRulesClient(self)

    @cast_models
    def create(
        self,
        agent_id: str,
        *,
        title: str,
        description: str,
        xi_workspace_id: str,
        priority: Optional[RulePriority] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentRule:
        """
        Add a behavioral rule to the named receptionist.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        title : str

        description : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        priority : typing.Optional[RulePriority]
            How strictly the receptionist follows a rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentRule
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.rules.create(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            title="adipisicing",
            description="enim nis",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            ReceptionCreateAgentRuleRequest,
            title=title,
            description=description,
            **dict[str, Any](
                {k: v for k, v in {"priority": priority}.items() if v is not SENTINEL}
            ),
        )
        Validator(ReceptionCreateAgentRuleRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}/rules",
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
            AgentRule,
            (
                None
                if response in (b"", "")
                else (
                    AgentRule.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentRule, response)
                )
            ),
        )

    @cast_models
    def update(
        self,
        agent_id: str,
        rule_id: str,
        *,
        title: str,
        description: str,
        xi_workspace_id: str,
        priority: Optional[RulePriority] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AgentRule:
        """
        Replace an existing rule on the named receptionist. Send every field: an omitted `priority` resets to `strict`.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        rule_id : str
            ID of the rule. Returned when you add one, and listed in the receptionist's `config.agent_rules`.

        title : str

        description : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        priority : typing.Optional[RulePriority]
            How strictly the receptionist follows a rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentRule
            Successful Response

        Examples
        --------
        from elevenlabs import ElevenLabs
        from elevenlabs.environment import ElevenLabsEnvironment

        client = ElevenLabs(
            environment=ElevenLabsEnvironment.PRODUCTION,
        )
        client.reception.receptionists.rules.update(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            rule_id="rule_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
            title="euproident ",
            description="ut dolore Duis ",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(rule_id, "rule_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            ReceptionUpdateAgentRuleRequest,
            title=title,
            description=description,
            **dict[str, Any](
                {k: v for k, v in {"priority": priority}.items() if v is not SENTINEL}
            ),
        )
        Validator(ReceptionUpdateAgentRuleRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}/rules/{{rule_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("agent_id", agent_id)
            .add_path("rule_id", rule_id)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AgentRule,
            (
                None
                if response in (b"", "")
                else (
                    AgentRule.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AgentRule, response)
                )
            ),
        )

    @cast_models
    def delete(
        self,
        agent_id: str,
        rule_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Delete a rule from the named receptionist.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        rule_id : str
            ID of the rule. Returned when you add one, and listed in the receptionist's `config.agent_rules`.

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
        client.reception.receptionists.rules.delete(
            agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            rule_id="rule_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            xi_workspace_id="xi-workspace-id",
        )
        """

        Validator(str).validate(agent_id, "agent_id")
        Validator(str).validate(rule_id, "rule_id")
        Validator(str).validate(xi_workspace_id, "xi_workspace_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/customer-facing-agents/{{agent_id}}/rules/{{rule_id}}",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_header("xi-workspace-id", xi_workspace_id)
            .add_path("agent_id", agent_id)
            .add_path("rule_id", rule_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)


class RawRulesClient:
    """
    Raw-response client for RulesClient.

    Each method delegates to the matching :class:`RulesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RulesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def create(
        self,
        agent_id: str,
        *,
        title: str,
        description: str,
        xi_workspace_id: str,
        priority: Optional[RulePriority] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentRule]:
        data = RulesClient.create(
            self._client,
            agent_id,
            title=title,
            description=description,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"priority": priority}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update(
        self,
        agent_id: str,
        rule_id: str,
        *,
        title: str,
        description: str,
        xi_workspace_id: str,
        priority: Optional[RulePriority] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentRule]:
        data = RulesClient.update(
            self._client,
            agent_id,
            rule_id,
            title=title,
            description=description,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"priority": priority}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        agent_id: str,
        rule_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = RulesClient.delete(
            self._client,
            agent_id,
            rule_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncRulesClient(RulesClient):
    """
    Async wrapper for RulesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRulesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRulesClient(self)

    def create(  # type: ignore[override]
        self,
        agent_id: str,
        *,
        title: str,
        description: str,
        xi_workspace_id: str,
        priority: Optional[RulePriority] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentRule]:
        """
        Add a behavioral rule to the named receptionist.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        title : str

        description : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        priority : typing.Optional[RulePriority]
            How strictly the receptionist follows a rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentRule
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
            await client.reception.receptionists.rules.create(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                title="adipisicing",
                description="enim nis",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            agent_id,
            title=title,
            description=description,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"priority": priority}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def update(  # type: ignore[override]
        self,
        agent_id: str,
        rule_id: str,
        *,
        title: str,
        description: str,
        xi_workspace_id: str,
        priority: Optional[RulePriority] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AgentRule]:
        """
        Replace an existing rule on the named receptionist. Send every field: an omitted `priority` resets to `strict`.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        rule_id : str
            ID of the rule. Returned when you add one, and listed in the receptionist's `config.agent_rules`.

        title : str

        description : str

        xi_workspace_id : str
            The customer workspace a reseller's API key acts on.

        priority : typing.Optional[RulePriority]
            How strictly the receptionist follows a rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentRule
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
            await client.reception.receptionists.rules.update(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                rule_id="rule_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
                title="euproident ",
                description="ut dolore Duis ",
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
            agent_id,
            rule_id,
            title=title,
            description=description,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"priority": priority}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def delete(  # type: ignore[override]
        self,
        agent_id: str,
        rule_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Delete a rule from the named receptionist.

        Parameters
        ----------
        agent_id : str
            ID of the receptionist. List them with `GET /v1/reception/customer-facing-agents`.

        rule_id : str
            ID of the rule. Returned when you add one, and listed in the receptionist's `config.agent_rules`.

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
            await client.reception.receptionists.rules.delete(
                agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                rule_id="rule_4801jx8k3m5n7p9q2r4s6t8v0w2y",
                xi_workspace_id="xi-workspace-id",
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
            agent_id,
            rule_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )


class AsyncRawRulesClient:
    """
    Async raw-response client for AsyncRulesClient.
    """

    def __init__(self, client: AsyncRulesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def create(
        self,
        agent_id: str,
        *,
        title: str,
        description: str,
        xi_workspace_id: str,
        priority: Optional[RulePriority] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentRule]:
        data = await AsyncRulesClient.create(
            self._client,
            agent_id,
            title=title,
            description=description,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"priority": priority}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update(
        self,
        agent_id: str,
        rule_id: str,
        *,
        title: str,
        description: str,
        xi_workspace_id: str,
        priority: Optional[RulePriority] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentRule]:
        data = await AsyncRulesClient.update(
            self._client,
            agent_id,
            rule_id,
            title=title,
            description=description,
            xi_workspace_id=xi_workspace_id,
            **dict[str, Any](
                {k: v for k, v in {"priority": priority}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        agent_id: str,
        rule_id: str,
        *,
        xi_workspace_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncRulesClient.delete(
            self._client,
            agent_id,
            rule_id,
            xi_workspace_id=xi_workspace_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
