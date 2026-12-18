from typing import Any, Optional, cast as _typing_cast, Union
from ...services.utils.validator import Validator
from ...services.utils.base_service import BaseService
from ...types.utils.sentinel import SENTINEL
from ...types.utils.cast_models import cast_models
from ...types.utils.base_model import build_request_model
from ...types import (
    AssignResellerTierRequest,
    AssignResellerTierRequestBillingPeriod,
    ChangeResellerTierRequest,
    ChangeResellerTierRequestBillingPeriod,
    HttpValidationError,
)
from ...net.transport.serializer import Serializer
from ...net.transport.http_response import HttpResponse
from ...net.sdk_config import SdkConfig
from ...net.environment.environment import ElevenLabsEnvironment
from ...core.request_options import RequestOptions
from ...services.async_.utils.to_async import to_async
from typing import Awaitable


class SubscriptionsClient(BaseService):
    """
    Fern-style resource client for SubscriptionsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._assign_config: SdkConfig = {}
        self._change_config: SdkConfig = {}
        self._unassign_config: SdkConfig = {}
        self._restore_config: SdkConfig = {}
        self._cancel_pending_downgrade_config: SdkConfig = {}

    def set_assign_config(self, config: SdkConfig):
        """
        Sets method-level configuration for assign.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._assign_config = config
        return self

    def set_change_config(self, config: SdkConfig):
        """
        Sets method-level configuration for change.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._change_config = config
        return self

    def set_unassign_config(self, config: SdkConfig):
        """
        Sets method-level configuration for unassign.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._unassign_config = config
        return self

    def set_restore_config(self, config: SdkConfig):
        """
        Sets method-level configuration for restore.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._restore_config = config
        return self

    def set_cancel_pending_downgrade_config(self, config: SdkConfig):
        """
        Sets method-level configuration for cancel_pending_downgrade.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._cancel_pending_downgrade_config = config
        return self

    @property
    def with_raw_response(self) -> "RawSubscriptionsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawSubscriptionsClient(self)

    @cast_models
    def assign(
        self,
        workspace_id: str,
        *,
        tier_id: str,
        billing_period: Optional[AssignResellerTierRequestBillingPeriod] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Subscribe a reseller-attributed workspace to one of the reseller's tiers

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        tier_id : str

        billing_period : typing.Optional[AssignResellerTierRequestBillingPeriod]

        idempotency_key : typing.Optional[str]
            Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.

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
        client.reception.subscriptions.assign(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            tier_id="tier_id",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._assign_config, request_options
        )

        request_body = build_request_model(
            AssignResellerTierRequest,
            tier_id=tier_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "billing_period": billing_period,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(AssignResellerTierRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/subscription",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)

    @cast_models
    def change(
        self,
        workspace_id: str,
        *,
        tier_id: str,
        billing_period: Optional[ChangeResellerTierRequestBillingPeriod] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> dict:
        """
        Move a reseller-attributed workspace between the reseller's tiers. Upgrades apply immediately; downgrades and lateral moves take effect at the end of the billing period.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        tier_id : str

        billing_period : typing.Optional[ChangeResellerTierRequestBillingPeriod]

        idempotency_key : typing.Optional[str]
            Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.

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
        client.reception.subscriptions.change(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            tier_id="tier_id",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._change_config, request_options
        )

        request_body = build_request_model(
            ChangeResellerTierRequest,
            tier_id=tier_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "billing_period": billing_period,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ChangeResellerTierRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/subscription",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)

    @cast_models
    def unassign(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> dict:
        """
        End a reseller-attributed workspace's subscription at the end of the current billing period

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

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
        client.reception.subscriptions.unassign(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._unassign_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/subscription",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)

    @cast_models
    def restore(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> dict:
        """
        Undo a pending unassignment so the subscription renews normally

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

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
        client.reception.subscriptions.restore(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._restore_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/subscription/restore",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)

    @cast_models
    def cancel_pending_downgrade(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> dict:
        """
        Drop a scheduled downgrade, leaving the workspace on its current tier

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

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
        client.reception.subscriptions.cancel_pending_downgrade(
            workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
        )
        """

        Validator(str).validate(workspace_id, "workspace_id")

        resolved_config = self._get_resolved_config(
            self._cancel_pending_downgrade_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or ElevenLabsEnvironment.DEFAULT.url}/v1/reception/reseller/workspaces/{{workspace_id}}/subscription/cancel-downgrade",
                [],
                resolved_config,
            )
            .add_header("xi-api-key", self._global_headers.get("xi-api-key"))
            .add_path("workspace_id", workspace_id)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(dict, response)


class RawSubscriptionsClient:
    """
    Raw-response client for SubscriptionsClient.

    Each method delegates to the matching :class:`SubscriptionsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: SubscriptionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def assign(
        self,
        workspace_id: str,
        *,
        tier_id: str,
        billing_period: Optional[AssignResellerTierRequestBillingPeriod] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = SubscriptionsClient.assign(
            self._client,
            workspace_id,
            tier_id=tier_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "billing_period": billing_period,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def change(
        self,
        workspace_id: str,
        *,
        tier_id: str,
        billing_period: Optional[ChangeResellerTierRequestBillingPeriod] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = SubscriptionsClient.change(
            self._client,
            workspace_id,
            tier_id=tier_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "billing_period": billing_period,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def unassign(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[dict]:
        data = SubscriptionsClient.unassign(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def restore(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[dict]:
        data = SubscriptionsClient.restore(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def cancel_pending_downgrade(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[dict]:
        data = SubscriptionsClient.cancel_pending_downgrade(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncSubscriptionsClient(SubscriptionsClient):
    """
    Async wrapper for SubscriptionsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawSubscriptionsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawSubscriptionsClient(self)

    def assign(  # type: ignore[override]
        self,
        workspace_id: str,
        *,
        tier_id: str,
        billing_period: Optional[AssignResellerTierRequestBillingPeriod] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Subscribe a reseller-attributed workspace to one of the reseller's tiers

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        tier_id : str

        billing_period : typing.Optional[AssignResellerTierRequestBillingPeriod]

        idempotency_key : typing.Optional[str]
            Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.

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
            await client.reception.subscriptions.assign(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
                tier_id="tier_id",
            )


        asyncio.run(main())
        """
        return to_async(super().assign)(
            workspace_id,
            tier_id=tier_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "billing_period": billing_period,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def change(  # type: ignore[override]
        self,
        workspace_id: str,
        *,
        tier_id: str,
        billing_period: Optional[ChangeResellerTierRequestBillingPeriod] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[dict]:
        """
        Move a reseller-attributed workspace between the reseller's tiers. Upgrades apply immediately; downgrades and lateral moves take effect at the end of the billing period.

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

        tier_id : str

        billing_period : typing.Optional[ChangeResellerTierRequestBillingPeriod]

        idempotency_key : typing.Optional[str]
            Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.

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
            await client.reception.subscriptions.change(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
                tier_id="tier_id",
            )


        asyncio.run(main())
        """
        return to_async(super().change)(
            workspace_id,
            tier_id=tier_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "billing_period": billing_period,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def unassign(  # type: ignore[override]
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[dict]:
        """
        End a reseller-attributed workspace's subscription at the end of the current billing period

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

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
            await client.reception.subscriptions.unassign(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            )


        asyncio.run(main())
        """
        return to_async(super().unassign)(workspace_id, request_options=request_options)

    def restore(  # type: ignore[override]
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[dict]:
        """
        Undo a pending unassignment so the subscription renews normally

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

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
            await client.reception.subscriptions.restore(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            )


        asyncio.run(main())
        """
        return to_async(super().restore)(workspace_id, request_options=request_options)

    def cancel_pending_downgrade(  # type: ignore[override]
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[dict]:
        """
        Drop a scheduled downgrade, leaving the workspace on its current tier

        Parameters
        ----------
        workspace_id : str
            ID of the customer workspace. Returned when you provision one; list them with `GET /v1/reception/reseller/workspaces`.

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
            await client.reception.subscriptions.cancel_pending_downgrade(
                workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
            )


        asyncio.run(main())
        """
        return to_async(super().cancel_pending_downgrade)(
            workspace_id, request_options=request_options
        )


class AsyncRawSubscriptionsClient:
    """
    Async raw-response client for AsyncSubscriptionsClient.
    """

    def __init__(self, client: AsyncSubscriptionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def assign(
        self,
        workspace_id: str,
        *,
        tier_id: str,
        billing_period: Optional[AssignResellerTierRequestBillingPeriod] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncSubscriptionsClient.assign(
            self._client,
            workspace_id,
            tier_id=tier_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "billing_period": billing_period,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def change(
        self,
        workspace_id: str,
        *,
        tier_id: str,
        billing_period: Optional[ChangeResellerTierRequestBillingPeriod] = SENTINEL,
        idempotency_key: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[dict]:
        data = await AsyncSubscriptionsClient.change(
            self._client,
            workspace_id,
            tier_id=tier_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "billing_period": billing_period,
                        "idempotency_key": idempotency_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def unassign(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[dict]:
        data = await AsyncSubscriptionsClient.unassign(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def restore(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[dict]:
        data = await AsyncSubscriptionsClient.restore(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def cancel_pending_downgrade(
        self, workspace_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[dict]:
        data = await AsyncSubscriptionsClient.cancel_pending_downgrade(
            self._client, workspace_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
