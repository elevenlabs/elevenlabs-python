from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_tier_economics import ResellerTierEconomics

ResellerTierResponseCurrency = typing.Union[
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


class ResellerTierResponse(BaseModel):
    """A tier you can sell.

    :param tier_id: tier_id
    :type tier_id: str
    :param display_name: display_name
    :type display_name: str
    :param currency: What the prices are in. The same for every tier on a ladder.
    :type currency: ResellerTierResponseCurrency
    :param tier_economics: A tier's prices and the limits shown on its tier card.
    :type tier_economics: ResellerTierEconomics
    """

    tier_id: str
    display_name: str
    currency: ResellerTierResponseCurrency = Field(
        description="What the prices are in. The same for every tier on a ladder."
    )
    tier_economics: ResellerTierEconomics = Field(
        description="A tier's prices and the limits shown on its tier card."
    )
