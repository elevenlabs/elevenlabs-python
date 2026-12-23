from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from typing import Literal
from .utils.base_model import BaseModel
from .alerting_monitor_config import AlertingMonitorConfig
from .alerting_webhook_notifier_response import AlertingWebhookNotifierResponse
from .alerting_integration_notifier_response import AlertingIntegrationNotifierResponse


# fernMode variant type for a shared-component member of AlertingSettingsResponseNotifiersItem
class AlertingSettingsResponseNotifiersItem_Webhook(AlertingWebhookNotifierResponse):
    type: Literal["webhook"] = Field(default="webhook")


# fernMode variant type for a shared-component member of AlertingSettingsResponseNotifiersItem
class AlertingSettingsResponseNotifiersItem_Integration(
    AlertingIntegrationNotifierResponse
):
    type: Literal["integration"] = Field(default="integration")


# Union type for AlertingSettingsResponseNotifiersItem
# Pydantic selects the member by the value of its "type" field
AlertingSettingsResponseNotifiersItem = Annotated[
    Union[
        AlertingSettingsResponseNotifiersItem_Webhook,
        AlertingSettingsResponseNotifiersItem_Integration,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of AlertingSettingsResponseNotifiersItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AlertingSettingsResponseNotifiersItem_adapter: TypeAdapter[Any] = TypeAdapter(
    AlertingSettingsResponseNotifiersItem
)


class AlertingSettingsResponse(BaseModel):
    """Customer-facing view of alerting settings. Unlike AdminAlertingSettingsResponse, it has no internal_notifiers field: those are ElevenLabs-internal delivery channels whose URLs must never be returned outside the admin API.

    :param monitor_configs: monitor_configs, defaults to None
    :type monitor_configs: Dict[str, AlertingMonitorConfig], optional
    :param auto_resolve_after_inactive_minutes: auto_resolve_after_inactive_minutes, defaults to None
    :type auto_resolve_after_inactive_minutes: int, optional
    :param environments: environments, defaults to None
    :type environments: List[str], optional
    :param notifiers: notifiers, defaults to None
    :type notifiers: List[AlertingSettingsResponseNotifiersItem], optional
    """

    monitor_configs: Optional[Dict[str, AlertingMonitorConfig]] = Field(default=None)
    auto_resolve_after_inactive_minutes: Optional[int] = Field(default=None)
    environments: Optional[List[str]] = Field(default=None)
    notifiers: Optional[List[AlertingSettingsResponseNotifiersItem]] = Field(
        default=None
    )
