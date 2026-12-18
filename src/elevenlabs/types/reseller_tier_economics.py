from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .channel_pool import ChannelPool


class ResellerTierEconomics(BaseModel):
    """A tier's prices and the limits shown on its tier card.

    :param monthly_price_usd: What one month is sold for.
    :type monthly_price_usd: float
    :param annual_price_usd: What a year up front is sold for. Null for the trial.
    :type annual_price_usd: float
    :param included_minutes_per_month: Phone minutes included each month. A web minute draws half a minute, a chat message a tenth. 0 when channel_pools is set.
    :type included_minutes_per_month: float
    :param channel_pools: Monthly allowances per channel, in place of the included minutes, counted in minutes or messages, each with its overage price or none for a hard cap. Empty when the tier has included minutes., defaults to None
    :type channel_pools: List[ChannelPool], optional
    :param overage_price_per_minute_usd: Charged per minute past the included ones. Null for the trial and when channel_pools is set.
    :type overage_price_per_minute_usd: float
    :param max_phone_numbers: Phone numbers a workspace on this tier can hold at once.
    :type max_phone_numbers: int
    :param concurrent_calls: Calls a workspace on this tier can take at the same time.
    :type concurrent_calls: int
    :param max_active_locations: Business locations a workspace on this tier can have active.
    :type max_active_locations: int
    :param max_customer_facing_agents: Receptionists a workspace on this tier can have active.
    :type max_customer_facing_agents: int
    :param max_team_members: Team members a workspace on this tier can have, counting pending invites.
    :type max_team_members: int
    :param assistant_daily_messages: Messages the owner can send the Assistant each day.
    :type assistant_daily_messages: int
    """

    monthly_price_usd: float = Field(description="What one month is sold for.")
    annual_price_usd: Optional[float] = Field(
        description="What a year up front is sold for. Null for the trial."
    )
    included_minutes_per_month: float = Field(
        description="Phone minutes included each month. A web minute draws half a minute, a chat message a tenth. 0 when channel_pools is set."
    )
    channel_pools: Optional[List[ChannelPool]] = Field(
        default=None,
        description="Monthly allowances per channel, in place of the included minutes, counted in minutes or messages, each with its overage price or none for a hard cap. Empty when the tier has included minutes.",
    )
    overage_price_per_minute_usd: Optional[float] = Field(
        description="Charged per minute past the included ones. Null for the trial and when channel_pools is set."
    )
    max_phone_numbers: int = Field(
        description="Phone numbers a workspace on this tier can hold at once."
    )
    concurrent_calls: int = Field(
        description="Calls a workspace on this tier can take at the same time."
    )
    max_active_locations: int = Field(
        description="Business locations a workspace on this tier can have active."
    )
    max_customer_facing_agents: int = Field(
        description="Receptionists a workspace on this tier can have active."
    )
    max_team_members: int = Field(
        description="Team members a workspace on this tier can have, counting pending invites."
    )
    assistant_daily_messages: int = Field(
        description="Messages the owner can send the Assistant each day."
    )
