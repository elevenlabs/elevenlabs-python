from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .llm import Llm


class AgentMessagesOverrides(BaseModel):
    """AgentMessagesOverrides

    :param prompt: The prompt for the agent, defaults to None
    :type prompt: str, optional
    :param llm: The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment, defaults to None
    :type llm: Llm, optional
    :param language: Language of the agent, defaults to None
    :type language: str, optional
    :param tool_ids: If set, only these tools are available in the conversation, including tools on workflow nodes. Each ID must be attached to the agent., defaults to None
    :type tool_ids: List[str], optional
    :param native_mcp_server_ids: If set, the agent uses only these native MCP servers. Each ID must be attached to the agent., defaults to None
    :type native_mcp_server_ids: List[str], optional
    :param knowledge_base_ids: If set, the agent uses only these knowledge base documents. Each ID must be attached to the agent., defaults to None
    :type knowledge_base_ids: List[str], optional
    :param procedure_ids: If set, only these procedures are available to the starting agent. Each ID must be attached to that agent. An empty list disables all of that agent's procedures. Not applied after an agent transfer. Requires enable_procedure_ids_from_client., defaults to None
    :type procedure_ids: List[str], optional
    :param custom_llm_extra_body: Extra fields for the request body that goes to the custom LLM., defaults to None
    :type custom_llm_extra_body: Dict[str, Any], optional
    """

    prompt: Optional[str] = Field(default=None, description="The prompt for the agent")
    llm: Optional[Llm] = Field(
        default=None,
        description="The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment",
    )
    language: Optional[str] = Field(default=None, description="Language of the agent")
    tool_ids: Optional[List[str]] = Field(
        default=None,
        description="If set, only these tools are available in the conversation, including tools on workflow nodes. Each ID must be attached to the agent.",
    )
    native_mcp_server_ids: Optional[List[str]] = Field(
        default=None,
        description="If set, the agent uses only these native MCP servers. Each ID must be attached to the agent.",
    )
    knowledge_base_ids: Optional[List[str]] = Field(
        default=None,
        description="If set, the agent uses only these knowledge base documents. Each ID must be attached to the agent.",
    )
    procedure_ids: Optional[List[str]] = Field(
        default=None,
        description="If set, only these procedures are available to the starting agent. Each ID must be attached to that agent. An empty list disables all of that agent's procedures. Not applied after an agent transfer. Requires enable_procedure_ids_from_client.",
    )
    custom_llm_extra_body: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Extra fields for the request body that goes to the custom LLM.",
    )
