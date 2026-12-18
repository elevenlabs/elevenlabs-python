from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .user_memory_scale import UserMemoryScale
from .identity_policy_output import IdentityPolicyOutput


class UserMemorySettingsOutput(BaseModel):
    """Whether an agent remembers its end users, and how much of it it carries.

    :param enabled: Whether this agent reads and writes what it remembers about its users. User memories are for business or professional use only, and their use is covered by the ElevenLabs Data Processing Addendum. Each agent remembers its users apart: no agent reads what another learned. Memories are built from the agent's stored conversations, so a value its conversation history redaction removes is never remembered. Keeping special category data in memories requires a lawful basis and the notices and consents the DPA and the ElevenAgent Terms require; health data also requires a HIPAA BAA that permits processing it. Tell end users that the agent remembers them across conversations and give them a way to opt out; erase a user's memories with the Erase User Memory endpoint., defaults to None
    :type enabled: bool, optional
    :param scale: How much of a user's history an agent carries into the prompt., defaults to None
    :type scale: UserMemoryScale, optional
    :param identity_policy: Which end users an agent feature recognizes. Each feature that acts for an end user embeds its own, with its own default., defaults to None
    :type identity_policy: IdentityPolicyOutput, optional
    """

    enabled: Optional[bool] = Field(
        default=None,
        description="Whether this agent reads and writes what it remembers about its users. User memories are for business or professional use only, and their use is covered by the ElevenLabs Data Processing Addendum. Each agent remembers its users apart: no agent reads what another learned. Memories are built from the agent's stored conversations, so a value its conversation history redaction removes is never remembered. Keeping special category data in memories requires a lawful basis and the notices and consents the DPA and the ElevenAgent Terms require; health data also requires a HIPAA BAA that permits processing it. Tell end users that the agent remembers them across conversations and give them a way to opt out; erase a user's memories with the Erase User Memory endpoint.",
    )
    scale: Optional[UserMemoryScale] = Field(
        default=None,
        description="How much of a user's history an agent carries into the prompt.",
    )
    identity_policy: Optional[IdentityPolicyOutput] = Field(
        default=None,
        description="Which end users an agent feature recognizes. Each feature that acts for an end user embeds its own, with its own default.",
    )
