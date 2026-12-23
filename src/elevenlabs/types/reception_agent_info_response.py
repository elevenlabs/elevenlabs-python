from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .working_hours import WorkingHours
from .tool_call_sound_type import ToolCallSoundType
from .workspace_now import WorkspaceNow

ReceptionAgentInfoResponseCurrency = typing.Union[
    typing.Literal[
        "USD",
        "EUR",
        "GBP",
        "PLN",
        "CAD",
        "AUD",
        "CHF",
        "SEK",
        "NOK",
        "DKK",
        "ISK",
        "CZK",
        "HUF",
        "RON",
        "BGN",
        "JPY",
        "CNY",
        "TWD",
        "INR",
        "BRL",
        "MXN",
        "KRW",
        "SGD",
        "HKD",
        "NZD",
        "ZAR",
        "AED",
        "SAR",
        "QAR",
        "KWD",
        "ILS",
        "TRY",
        "THB",
        "IDR",
        "MYR",
        "PHP",
        "VND",
        "BDT",
        "RUB",
        "UAH",
        "CLP",
        "COP",
        "ARS",
        "PEN",
        "EGP",
        "NGN",
        "KES",
        "PKR",
        "GEL",
        "UYU",
        "CRC",
        "GTQ",
        "BOB",
        "PYG",
        "MAD",
        "JOD",
        "BHD",
        "OMR",
        "ZMW",
        "MKD",
        "NPR",
    ],
    typing.Any,
]


class ReceptionAgentInfoResponse(BaseModel):
    """The business profile, with the current time in the business's timezone.

    :param business_name: Name of the business., defaults to None
    :type business_name: str, optional
    :param business_country: ISO 3166-1 alpha-2 country code where the business is based (e.g. 'US', 'PL', 'DE')., defaults to None
    :type business_country: str, optional
    :param business_description: What the business does, given to the receptionist., defaults to None
    :type business_description: str, optional
    :param timezone: IANA timezone of the business., defaults to None
    :type timezone: str, optional
    :param currency: Currency code for all prices (ISO 4217), defaults to None
    :type currency: ReceptionAgentInfoResponseCurrency, optional
    :param operating_hours: operating_hours, defaults to None
    :type operating_hours: WorkingHours, optional
    :param tool_call_sound: Ambient sound played while any receptionist runs a tool (e.g. checking availability or looking up a client), filling the silence callers would otherwise hear. One sound for the whole workspace, because custom webhook and MCP tools are shared by every receptionist. Off when null., defaults to None
    :type tool_call_sound: ToolCallSoundType, optional
    :param id: ID of the business profile.
    :type id: str
    :param created_at_unix: When the business profile was created, as a Unix timestamp in seconds.
    :type created_at_unix: int
    :param updated_at_unix: When the business profile was last updated, as a Unix timestamp in seconds.
    :type updated_at_unix: int
    :param workspace_now: workspace_now, defaults to None
    :type workspace_now: WorkspaceNow, optional
    """

    business_name: Optional[str] = Field(
        default=None, description="Name of the business."
    )
    business_country: Optional[str] = Field(
        default=None,
        description="ISO 3166-1 alpha-2 country code where the business is based (e.g. 'US', 'PL', 'DE').",
    )
    business_description: Optional[str] = Field(
        default=None, description="What the business does, given to the receptionist."
    )
    timezone: Optional[str] = Field(
        default=None, description="IANA timezone of the business."
    )
    currency: Optional[ReceptionAgentInfoResponseCurrency] = Field(
        default=None, description="Currency code for all prices (ISO 4217)"
    )
    operating_hours: Optional[WorkingHours] = Field(default=None)
    tool_call_sound: Optional[ToolCallSoundType] = Field(
        default=None,
        description="Ambient sound played while any receptionist runs a tool (e.g. checking availability or looking up a client), filling the silence callers would otherwise hear. One sound for the whole workspace, because custom webhook and MCP tools are shared by every receptionist. Off when null.",
    )
    id: str = Field(description="ID of the business profile.")
    created_at_unix: int = Field(
        description="When the business profile was created, as a Unix timestamp in seconds."
    )
    updated_at_unix: int = Field(
        description="When the business profile was last updated, as a Unix timestamp in seconds."
    )
    workspace_now: Optional[WorkspaceNow] = Field(default=None)
