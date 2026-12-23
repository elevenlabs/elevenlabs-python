from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reception_customer_facing_config_output import ReceptionCustomerFacingConfigOutput
from .reception_customer_facing_agent_deactivation_reason import (
    ReceptionCustomerFacingAgentDeactivationReason,
)
from .reception_widget_appearance import ReceptionWidgetAppearance


class ReceptionCustomerFacingAgentResponse(BaseModel):
    """A receptionist.

    :param agent_id: ID of the ElevenLabs agent behind this receptionist., defaults to None
    :type agent_id: str, optional
    :param config: config, defaults to None
    :type config: ReceptionCustomerFacingConfigOutput, optional
    :param deactivated_at_unix: Unix timestamp when this receptionist was deactivated. None when active., defaults to None
    :type deactivated_at_unix: int, optional
    :param deactivation_reason: Why this receptionist was deactivated. None when active., defaults to None
    :type deactivation_reason: ReceptionCustomerFacingAgentDeactivationReason, optional
    :param name: Display name of the receptionist., defaults to None
    :type name: str, optional
    :param agent_exists: False when the receptionist's underlying agent was deleted; it cannot take calls until it is set up again., defaults to None
    :type agent_exists: bool, optional
    :param is_transfer_allowed: Whether this receptionist can configure and use transfer rules., defaults to None
    :type is_transfer_allowed: bool, optional
    :param widget: How the website widget looks. Null when the agent is missing. Unset labels follow the receptionist's language., defaults to None
    :type widget: ReceptionWidgetAppearance, optional
    :param is_active: Whether the receptionist is active. Inactive receptionists take no live calls., defaults to None
    :type is_active: bool, optional
    """

    agent_id: Optional[str] = Field(
        default=None, description="ID of the ElevenLabs agent behind this receptionist."
    )
    config: Optional[ReceptionCustomerFacingConfigOutput] = Field(default=None)
    deactivated_at_unix: Optional[int] = Field(
        default=None,
        description="Unix timestamp when this receptionist was deactivated. None when active.",
    )
    deactivation_reason: Optional[ReceptionCustomerFacingAgentDeactivationReason] = (
        Field(
            default=None,
            description="Why this receptionist was deactivated. None when active.",
        )
    )
    name: Optional[str] = Field(
        default=None, description="Display name of the receptionist."
    )
    agent_exists: Optional[bool] = Field(
        default=None,
        description="False when the receptionist's underlying agent was deleted; it cannot take calls until it is set up again.",
    )
    is_transfer_allowed: Optional[bool] = Field(
        default=None,
        description="Whether this receptionist can configure and use transfer rules.",
    )
    widget: Optional[ReceptionWidgetAppearance] = Field(
        default=None,
        description="How the website widget looks. Null when the agent is missing. Unset labels follow the receptionist's language.",
    )
    is_active: Optional[bool] = Field(
        default=None,
        description="Whether the receptionist is active. Inactive receptionists take no live calls.",
    )
