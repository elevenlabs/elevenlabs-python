from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .procedure_version_ref import ProcedureVersionRef
from .withheld import Withheld

# Union type for BodyPatchAgentScopedRouteProcedures
# Pydantic will attempt to validate against each type in order
BodyPatchAgentScopedRouteProcedures = Union[Dict[str, ProcedureVersionRef], Withheld]
# TypeAdapter for runtime validation of BodyPatchAgentScopedRouteProcedures
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

BodyPatchAgentScopedRouteProcedures_adapter: TypeAdapter[Any] = TypeAdapter(
    BodyPatchAgentScopedRouteProcedures
)


class BodyPatchAgentScopedRoute(BaseModel):
    """BodyPatchAgentScopedRoute

    :param conversation_config: Conversation configuration for an agent, defaults to None
    :type conversation_config: Dict[str, Any], optional
    :param platform_settings: Platform settings for the agent are all settings that aren't related to the conversation orchestration and content., defaults to None
    :type platform_settings: Dict[str, Any], optional
    :param workflow: Workflow for the agent. This is used to define the flow of the conversation and how the agent interacts with tools., defaults to None
    :type workflow: Dict[str, Any], optional
    :param name: A name to make the agent easier to find, defaults to None
    :type name: str, optional
    :param tags: Tags to help classify and filter the agent, defaults to None
    :type tags: List[str], optional
    :param version_description: Description for this version when publishing changes (only applicable for versioned agents), defaults to None
    :type version_description: str, optional
    :param procedures: Procedure versions to publish, keyed by procedure_id. When provided, this map replaces the procedures from the current draft or branch tip. When omitted or null, unpublished procedure edits are used if present; otherwise, the branch tip's procedures are retained. Pass an empty object to remove all procedures. A withheld marker keeps the branch tip's procedures and ignores unpublished procedure edits., defaults to None
    :type procedures: BodyPatchAgentScopedRouteProcedures, optional
    """

    conversation_config: Optional[Dict[str, Any]] = Field(
        default=None, description="Conversation configuration for an agent"
    )
    platform_settings: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Platform settings for the agent are all settings that aren't related to the conversation orchestration and content.",
    )
    workflow: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Workflow for the agent. This is used to define the flow of the conversation and how the agent interacts with tools.",
    )
    name: Optional[str] = Field(
        default=None, description="A name to make the agent easier to find"
    )
    tags: Optional[List[str]] = Field(
        default=None, description="Tags to help classify and filter the agent"
    )
    version_description: Optional[str] = Field(
        default=None,
        description="Description for this version when publishing changes (only applicable for versioned agents)",
    )
    procedures: Optional[BodyPatchAgentScopedRouteProcedures] = Field(
        default=None,
        description="Procedure versions to publish, keyed by procedure_id. When provided, this map replaces the procedures from the current draft or branch tip. When omitted or null, unpublished procedure edits are used if present; otherwise, the branch tip's procedures are retained. Pass an empty object to remove all procedures. A withheld marker keeps the branch tip's procedures and ignores unpublished procedure edits.",
    )
