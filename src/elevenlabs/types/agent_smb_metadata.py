from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .smb_agent_type import SmbAgentType


class AgentSmbMetadata(BaseModel):
    """Identifies an agent as part of the SMB product.

    :param agent_type: agent_type
    :type agent_type: SmbAgentType
    :param is_ephemeral: True for pre-signup onboarding agents that have not yet been transferred to a user workspace., defaults to None
    :type is_ephemeral: bool, optional
    :param source_fingerprint: Hash of the SMB data+code inputs this agent was last regenerated against; the conversation-start drift gate. None (unstamped) regenerates once on the next conversation., defaults to None
    :type source_fingerprint: str, optional
    """

    agent_type: SmbAgentType
    is_ephemeral: Optional[bool] = Field(
        default=None,
        description="True for pre-signup onboarding agents that have not yet been transferred to a user workspace.",
    )
    source_fingerprint: Optional[str] = Field(
        default=None,
        description="Hash of the SMB data+code inputs this agent was last regenerated against; the conversation-start drift gate. None (unstamped) regenerates once on the next conversation.",
    )
