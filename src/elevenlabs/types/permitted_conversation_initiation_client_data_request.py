from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .permitted_conversation_config_client_override import (
    PermittedConversationConfigClientOverride,
)
from .conversation_initiation_source_info import ConversationInitiationSourceInfo


class PermittedConversationInitiationClientDataRequest(BaseModel):
    """PermittedConversationInitiationClientDataRequest

    :param conversation_config_override: conversation_config_override, defaults to None
    :type conversation_config_override: PermittedConversationConfigClientOverride, optional
    :param custom_llm_extra_body: custom_llm_extra_body, defaults to None
    :type custom_llm_extra_body: Dict[str, Any], optional
    :param user_id: ID of the end user participating in this conversation (for agent owner's user identification), defaults to None
    :type user_id: str, optional
    :param source_info: Information about the source of conversation initiation, defaults to None
    :type source_info: ConversationInitiationSourceInfo, optional
    :param branch_id: ID of the agent branch to use for this conversation, defaults to None
    :type branch_id: str, optional
    :param environment: Environment to use for resolving environment variables, defaults to None
    :type environment: str, optional
    :param starting_workflow_node_id: If set, start the workflow at this node id instead of the default entry, defaults to None
    :type starting_workflow_node_id: str, optional
    :param procedure_ids: If set, only these procedures are available to the starting agent. Each ID must be attached to that agent; unknown IDs fail conversation start. An empty list disables all of that agent's procedures. Not applied after an agent transfer. Requires enable_procedure_ids_from_client., defaults to None
    :type procedure_ids: List[str], optional
    :param start_procedure_ids: If set, these free-form procedures start when the conversation starts. Accepts at most five IDs. Each ID must be available after procedure_ids is applied. Unknown IDs and structured procedures fail conversation start. Requires enable_procedure_ids_from_client., defaults to None
    :type start_procedure_ids: List[str], optional
    :param dynamic_variables: dynamic_variables, defaults to None
    :type dynamic_variables: Dict[str, Any], optional
    """

    conversation_config_override: Optional[
        PermittedConversationConfigClientOverride
    ] = Field(default=None)
    custom_llm_extra_body: Optional[Dict[str, Any]] = Field(default=None)
    user_id: Optional[str] = Field(
        default=None,
        description="ID of the end user participating in this conversation (for agent owner's user identification)",
    )
    source_info: Optional[ConversationInitiationSourceInfo] = Field(
        default=None,
        description="Information about the source of conversation initiation",
    )
    branch_id: Optional[str] = Field(
        default=None, description="ID of the agent branch to use for this conversation"
    )
    environment: Optional[str] = Field(
        default=None,
        description="Environment to use for resolving environment variables",
    )
    starting_workflow_node_id: Optional[str] = Field(
        default=None,
        description="If set, start the workflow at this node id instead of the default entry",
    )
    procedure_ids: Optional[List[str]] = Field(
        default=None,
        description="If set, only these procedures are available to the starting agent. Each ID must be attached to that agent; unknown IDs fail conversation start. An empty list disables all of that agent's procedures. Not applied after an agent transfer. Requires enable_procedure_ids_from_client.",
    )
    start_procedure_ids: Optional[List[str]] = Field(
        default=None,
        description="If set, these free-form procedures start when the conversation starts. Accepts at most five IDs. Each ID must be available after procedure_ids is applied. Unknown IDs and structured procedures fail conversation start. Requires enable_procedure_ids_from_client.",
    )
    dynamic_variables: Optional[Dict[str, Any]] = Field(default=None)
