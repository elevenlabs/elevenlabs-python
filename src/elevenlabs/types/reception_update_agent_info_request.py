from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .working_hours import WorkingHours
from .tool_call_sound_type import ToolCallSoundType

ReceptionUpdateAgentInfoRequestCurrency = typing.Union[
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


class ReceptionUpdateAgentInfoRequest(BaseModel):
    """Fields to change on the business profile.

    :param business_name: Name of the business., defaults to None
    :type business_name: str, optional
    :param business_country: ISO 3166-1 alpha-2 country code where the business is based (e.g. 'US', 'PL', 'DE')., defaults to None
    :type business_country: str, optional
    :param business_description: What the business does, given to the receptionist., defaults to None
    :type business_description: str, optional
    :param timezone: IANA timezone of the business., defaults to None
    :type timezone: str, optional
    :param currency: Currency code for all prices (ISO 4217), defaults to None
    :type currency: ReceptionUpdateAgentInfoRequestCurrency, optional
    :param operating_hours: operating_hours, defaults to None
    :type operating_hours: WorkingHours, optional
    :param tool_call_sound: Ambient sound played while any receptionist runs a tool (e.g. checking availability or looking up a client), filling the silence callers would otherwise hear. One sound for the whole workspace, because custom webhook and MCP tools are shared by every receptionist. Off when null., defaults to None
    :type tool_call_sound: ToolCallSoundType, optional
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
    currency: Optional[ReceptionUpdateAgentInfoRequestCurrency] = Field(
        default=None, description="Currency code for all prices (ISO 4217)"
    )
    operating_hours: Optional[WorkingHours] = Field(default=None)
    tool_call_sound: Optional[ToolCallSoundType] = Field(
        default=None,
        description="Ambient sound played while any receptionist runs a tool (e.g. checking availability or looking up a client), filling the silence callers would otherwise hear. One sound for the whole workspace, because custom webhook and MCP tools are shared by every receptionist. Off when null.",
    )
