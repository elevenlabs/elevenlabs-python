from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .conversational_config import ConversationalConfig
from .agent_platform_settings_request_model import AgentPlatformSettingsRequestModel
from .agent_workflow_request_model import AgentWorkflowRequestModel


class AdhocAgentConfigOverrideForTestRequestModel(BaseModel):
    """AdhocAgentConfigOverrideForTestRequestModel

    :param conversation_config: conversation_config, defaults to None
    :type conversation_config: ConversationalConfig, optional
    :param platform_settings: platform_settings, defaults to None
    :type platform_settings: AgentPlatformSettingsRequestModel, optional
    :param workflow: A workflow to run instead of the agent's. It replaces the agent's workflow whole., defaults to None
    :type workflow: AgentWorkflowRequestModel, optional
    """

    conversation_config: Optional[ConversationalConfig] = Field(default=None)
    platform_settings: Optional[AgentPlatformSettingsRequestModel] = Field(default=None)
    workflow: Optional[AgentWorkflowRequestModel] = Field(
        default=None,
        description="A workflow to run instead of the agent's. It replaces the agent's workflow whole.",
    )
