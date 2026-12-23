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
from .alerting_webhook_notifier import AlertingWebhookNotifier
from .alerting_integration_notifier import AlertingIntegrationNotifier


# fernMode variant type for a shared-component member of AlertingSettingsNotifiersItem
class AlertingSettingsNotifiersItem_Webhook(AlertingWebhookNotifier):
    type: Literal["webhook"] = Field(default="webhook")


# fernMode variant type for a shared-component member of AlertingSettingsNotifiersItem
class AlertingSettingsNotifiersItem_Integration(AlertingIntegrationNotifier):
    type: Literal["integration"] = Field(default="integration")


# Union type for AlertingSettingsNotifiersItem
# Pydantic selects the member by the value of its "type" field
AlertingSettingsNotifiersItem = Annotated[
    Union[
        AlertingSettingsNotifiersItem_Webhook, AlertingSettingsNotifiersItem_Integration
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of AlertingSettingsNotifiersItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AlertingSettingsNotifiersItem_adapter: TypeAdapter[Any] = TypeAdapter(
    AlertingSettingsNotifiersItem
)


class AlertingSettings(BaseModel):
    """Alerting configuration used at both per-agent and per-workspace level. Cascade order for per-monitor threshold and auto-resolve: agent → workspace → system default.

    :param monitor_configs: Alerting configuration keyed by monitor name., defaults to None
    :type monitor_configs: Dict[str, AlertingMonitorConfig], optional
    :param auto_resolve_after_inactive_minutes: How many minutes an alert can stay inactive before it is auto-resolved. Unset values fall through to the next layer., defaults to None
    :type auto_resolve_after_inactive_minutes: int, optional
    :param environments: Environments whose conversations are monitored, e.g. ``['production']``. The list must include ``production``. Unset values fall through to the next layer; when no layer sets it, every environment is monitored., defaults to None
    :type environments: List[str], optional
    :param notifiers: Delivery channels for alert lifecycle notifications. Stacked with other layers and deduped by ``webhook_id``, PagerDuty ``connection_id``, or Slack ``(connection_id, channel_id)``., defaults to None
    :type notifiers: List[AlertingSettingsNotifiersItem], optional
    """

    monitor_configs: Optional[Dict[str, AlertingMonitorConfig]] = Field(
        default=None, description="Alerting configuration keyed by monitor name."
    )
    auto_resolve_after_inactive_minutes: Optional[int] = Field(
        default=None,
        description="How many minutes an alert can stay inactive before it is auto-resolved. Unset values fall through to the next layer.",
    )
    environments: Optional[List[str]] = Field(
        default=None,
        description="Environments whose conversations are monitored, e.g. ``['production']``. The list must include ``production``. Unset values fall through to the next layer; when no layer sets it, every environment is monitored.",
    )
    notifiers: Optional[List[AlertingSettingsNotifiersItem]] = Field(
        default=None,
        description="Delivery channels for alert lifecycle notifications. Stacked with other layers and deduped by ``webhook_id``, PagerDuty ``connection_id``, or Slack ``(connection_id, channel_id)``.",
    )
