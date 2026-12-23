from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .campaign_status import CampaignStatus
from .campaign_policy_snapshot import CampaignPolicySnapshot
from .campaign_variant import CampaignVariant
from .campaign_source import CampaignSource
from .outbound_channel import OutboundChannel
from .outbound_mode import OutboundMode
from .campaign_summary_counts import CampaignSummaryCounts
from .phone_channel_config_output import PhoneChannelConfigOutput
from .whats_app_channel_config import WhatsAppChannelConfig


# fernMode variant type for a shared-component member of CampaignResponseChannelConfig
class CampaignResponseChannelConfig_Phone(PhoneChannelConfigOutput):
    channel: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of CampaignResponseChannelConfig
class CampaignResponseChannelConfig_Whatsapp(WhatsAppChannelConfig):
    channel: Literal["whatsapp"] = Field(default="whatsapp")


# Union type for CampaignResponseChannelConfig
# Pydantic selects the member by the value of its "channel" field
CampaignResponseChannelConfig = Annotated[
    Union[CampaignResponseChannelConfig_Phone, CampaignResponseChannelConfig_Whatsapp],
    Field(discriminator="channel"),
]
# TypeAdapter for runtime validation of CampaignResponseChannelConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CampaignResponseChannelConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    CampaignResponseChannelConfig
)


class CampaignResponse(BaseModel):
    """CampaignResponse

    :param campaign_id: campaign_id
    :type campaign_id: str
    :param call_name: The campaign's name.
    :type call_name: str
    :param agent_id: agent_id
    :type agent_id: str
    :param channel_config: channel_config
    :type channel_config: CampaignResponseChannelConfig
    :param status: status
    :type status: CampaignStatus
    :param policy: The policy the campaign took when it was created, laid out like a submitted `policy`.
    :type policy: CampaignPolicySnapshot
    :param variant: variant
    :type variant: CampaignVariant
    :param source: Whether the campaign was created in the app or through the API.
    :type source: CampaignSource
    :param created_at_unix: created_at_unix
    :type created_at_unix: int
    :param created_by_user_id: The ID of the workspace member who created the campaign.
    :type created_by_user_id: str
    :param scheduled_time_unix: When the campaign starts calling; unset to start once created.
    :type scheduled_time_unix: int
    :param updated_at_unix: updated_at_unix
    :type updated_at_unix: int
    :param branch_id: The agent branch the campaign calls with.
    :type branch_id: str
    :param environment: The environment the agent's environment variables resolve in.
    :type environment: str
    :param target_concurrency_limit: The most calls the campaign places at once.
    :type target_concurrency_limit: int
    :param channel: channel
    :type channel: OutboundChannel
    :param mode: mode
    :type mode: OutboundMode
    :param counts: counts
    :type counts: CampaignSummaryCounts
    :param agent_name: agent_name
    :type agent_name: str
    """

    campaign_id: str
    call_name: str = Field(description="The campaign's name.")
    agent_id: str
    channel_config: CampaignResponseChannelConfig
    status: CampaignStatus
    policy: CampaignPolicySnapshot = Field(
        description="The policy the campaign took when it was created, laid out like a submitted `policy`."
    )
    variant: CampaignVariant
    source: Optional[CampaignSource] = Field(
        description="Whether the campaign was created in the app or through the API."
    )
    created_at_unix: int
    created_by_user_id: str = Field(
        description="The ID of the workspace member who created the campaign."
    )
    scheduled_time_unix: Optional[int] = Field(
        description="When the campaign starts calling; unset to start once created."
    )
    updated_at_unix: int
    branch_id: Optional[str] = Field(
        description="The agent branch the campaign calls with."
    )
    environment: Optional[str] = Field(
        description="The environment the agent's environment variables resolve in."
    )
    target_concurrency_limit: Optional[int] = Field(
        description="The most calls the campaign places at once."
    )
    channel: OutboundChannel
    mode: OutboundMode
    counts: CampaignSummaryCounts
    agent_name: str
