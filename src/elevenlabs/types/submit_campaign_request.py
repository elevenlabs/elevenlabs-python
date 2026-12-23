from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .submit_campaign_recipient import SubmitCampaignRecipient
from .policy_config_input import PolicyConfigInput
from .campaign_variant import CampaignVariant
from .phone_channel_config_input import PhoneChannelConfigInput
from .submit_whats_app_channel_config import SubmitWhatsAppChannelConfig


# fernMode variant type for a shared-component member of SubmitCampaignRequestChannelConfig
class SubmitCampaignRequestChannelConfig_Phone(PhoneChannelConfigInput):
    channel: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of SubmitCampaignRequestChannelConfig
class SubmitCampaignRequestChannelConfig_Whatsapp(SubmitWhatsAppChannelConfig):
    channel: Literal["whatsapp"] = Field(default="whatsapp")


# Union type for SubmitCampaignRequestChannelConfig
# Pydantic selects the member by the value of its "channel" field
SubmitCampaignRequestChannelConfig = Annotated[
    Union[
        SubmitCampaignRequestChannelConfig_Phone,
        SubmitCampaignRequestChannelConfig_Whatsapp,
    ],
    Field(discriminator="channel"),
]
# TypeAdapter for runtime validation of SubmitCampaignRequestChannelConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SubmitCampaignRequestChannelConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    SubmitCampaignRequestChannelConfig
)


class SubmitCampaignRequest(BaseModel):
    """SubmitCampaignRequest

    :param call_name: The campaign's name.
    :type call_name: str
    :param agent_id: The agent that places the calls.
    :type agent_id: str
    :param recipients: Who to call. Each recipient becomes a lead of the campaign.
    :type recipients: List[SubmitCampaignRecipient]
    :param scheduled_time_unix: When to start calling; omit to start now. Calls still wait for the next calling window., defaults to None
    :type scheduled_time_unix: int, optional
    :param timezone: IANA timezone to read the calling windows in, overriding the policy's., defaults to None
    :type timezone: str, optional
    :param branch_id: The agent branch to call with., defaults to None
    :type branch_id: str, optional
    :param environment: The environment to resolve the agent's environment variables in., defaults to None
    :type environment: str, optional
    :param target_concurrency_limit: The most calls to place at once., defaults to None
    :type target_concurrency_limit: int, optional
    :param idempotency_key: Makes the request safe to retry: a repeat with the same key returns the campaign it created., defaults to None
    :type idempotency_key: str, optional
    :param policy: Policy to snapshot onto the campaign. When set, it wins over the workspace default and any per-agent override; when omitted, the workspace configuration must exist and supplies the policy., defaults to None
    :type policy: PolicyConfigInput, optional
    :param variant: `simple` runs one attempt per recipient with always-on calling windows and nothing collected, and cannot be combined with `policy`. `advanced` uses `policy` or the workspace configuration, and is the default for voice campaigns., defaults to None
    :type variant: CampaignVariant, optional
    :param channel_config: channel_config
    :type channel_config: SubmitCampaignRequestChannelConfig
    """

    call_name: str = Field(description="The campaign's name.")
    agent_id: str = Field(description="The agent that places the calls.")
    recipients: List[SubmitCampaignRecipient] = Field(
        description="Who to call. Each recipient becomes a lead of the campaign."
    )
    scheduled_time_unix: Optional[int] = Field(
        default=None,
        description="When to start calling; omit to start now. Calls still wait for the next calling window.",
    )
    timezone: Optional[str] = Field(
        default=None,
        description="IANA timezone to read the calling windows in, overriding the policy's.",
    )
    branch_id: Optional[str] = Field(
        default=None, description="The agent branch to call with."
    )
    environment: Optional[str] = Field(
        default=None,
        description="The environment to resolve the agent's environment variables in.",
    )
    target_concurrency_limit: Optional[int] = Field(
        default=None, description="The most calls to place at once."
    )
    idempotency_key: Optional[str] = Field(
        default=None,
        description="Makes the request safe to retry: a repeat with the same key returns the campaign it created.",
    )
    policy: Optional[PolicyConfigInput] = Field(
        default=None,
        description="Policy to snapshot onto the campaign. When set, it wins over the workspace default and any per-agent override; when omitted, the workspace configuration must exist and supplies the policy.",
    )
    variant: Optional[CampaignVariant] = Field(
        default=None,
        description="`simple` runs one attempt per recipient with always-on calling windows and nothing collected, and cannot be combined with `policy`. `advanced` uses `policy` or the workspace configuration, and is the default for voice campaigns.",
    )
    channel_config: SubmitCampaignRequestChannelConfig
