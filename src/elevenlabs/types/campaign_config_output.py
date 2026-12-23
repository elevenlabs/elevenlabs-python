from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .policy_config_output import PolicyConfigOutput
from .agent_policy_override_output import AgentPolicyOverrideOutput


class CampaignConfigOutput(BaseModel):
    """CampaignConfigOutput

    :param policy: policy, defaults to None
    :type policy: PolicyConfigOutput, optional
    :param agent_policies: Overrides of `policy`, keyed by agent ID., defaults to None
    :type agent_policies: Dict[str, AgentPolicyOverrideOutput], optional
    :param whatsapp_voice_policy: Overrides for WhatsApp voice campaigns, layered between the workspace policy and an agent's overrides. Sections left out follow WhatsApp voice's built-in defaults., defaults to None
    :type whatsapp_voice_policy: AgentPolicyOverrideOutput, optional
    """

    policy: Optional[PolicyConfigOutput] = Field(default=None)
    agent_policies: Optional[Dict[str, AgentPolicyOverrideOutput]] = Field(
        default=None, description="Overrides of `policy`, keyed by agent ID."
    )
    whatsapp_voice_policy: Optional[AgentPolicyOverrideOutput] = Field(
        default=None,
        description="Overrides for WhatsApp voice campaigns, layered between the workspace policy and an agent's overrides. Sections left out follow WhatsApp voice's built-in defaults.",
    )
