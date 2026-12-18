from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reception_customer_facing_config_patch import ReceptionCustomerFacingConfigPatch
from .reception_widget_appearance import ReceptionWidgetAppearance


class ReceptionUpdateCustomerFacingAgentRequest(BaseModel):
    """ReceptionUpdateCustomerFacingAgentRequest

    :param config: Receptionist settings to change; omitted settings keep their value., defaults to None
    :type config: ReceptionCustomerFacingConfigPatch, optional
    :param name: New display name for the receptionist., defaults to None
    :type name: str, optional
    :param widget: New website widget appearance., defaults to None
    :type widget: ReceptionWidgetAppearance, optional
    """

    config: Optional[ReceptionCustomerFacingConfigPatch] = Field(
        default=None,
        description="Receptionist settings to change; omitted settings keep their value.",
    )
    name: Optional[str] = Field(
        default=None, description="New display name for the receptionist."
    )
    widget: Optional[ReceptionWidgetAppearance] = Field(
        default=None, description="New website widget appearance."
    )
