from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .procedure_type import ProcedureType
from .procedure_visibility_output import ProcedureVisibilityOutput


class ProcedureListItemResponseModel(BaseModel):
    """ProcedureListItemResponseModel

    :param procedure_id: Procedure ID
    :type procedure_id: str
    :param version_id: Version ID of a version of the procedure. None for a procedure never versioned., defaults to None
    :type version_id: str, optional
    :param name: Procedure name, defaults to None
    :type name: str, optional
    :param type: type
    :type type: ProcedureType
    :param trigger: When the agent should use this procedure. Empty string means this is a sub-procedure that should only start when another procedure references it., defaults to None
    :type trigger: str, optional
    :param referenced_tool_ids: Tool IDs referenced in the procedure content, defaults to None
    :type referenced_tool_ids: List[str], optional
    :param referenced_kb_ids: Knowledge base IDs referenced in the procedure content, defaults to None
    :type referenced_kb_ids: List[str], optional
    :param referenced_procedure_ids: Procedure IDs referenced in the procedure content, defaults to None
    :type referenced_procedure_ids: List[str], optional
    :param referenced_dynamic_variables: Dynamic variable names used in the procedure content, defaults to None
    :type referenced_dynamic_variables: List[str], optional
    :param written_dynamic_variables: Dynamic variable names written by Update state steps, defaults to None
    :type written_dynamic_variables: List[str], optional
    :param folder_parent_id: Procedure ID of the folder this procedure is placed in. None means root., defaults to None
    :type folder_parent_id: str, optional
    :param visibility: The condition that controls if the procedure is visible to the agent in its procedure menu. None means always visible., defaults to None
    :type visibility: ProcedureVisibilityOutput, optional
    :param has_draft: True when the procedure has unpublished draft changes on this branch (a newly created or edited procedure not yet published). When true, the name, type, and trigger reflect that draft.
    :type has_draft: bool
    """

    procedure_id: str = Field(description="Procedure ID")
    version_id: Optional[str] = Field(
        default=None,
        description="Version ID of a version of the procedure. None for a procedure never versioned.",
    )
    name: Optional[str] = Field(default=None, description="Procedure name")
    type: ProcedureType
    trigger: Optional[str] = Field(
        default=None,
        description="When the agent should use this procedure. Empty string means this is a sub-procedure that should only start when another procedure references it.",
    )
    referenced_tool_ids: Optional[List[str]] = Field(
        default=None, description="Tool IDs referenced in the procedure content"
    )
    referenced_kb_ids: Optional[List[str]] = Field(
        default=None,
        description="Knowledge base IDs referenced in the procedure content",
    )
    referenced_procedure_ids: Optional[List[str]] = Field(
        default=None, description="Procedure IDs referenced in the procedure content"
    )
    referenced_dynamic_variables: Optional[List[str]] = Field(
        default=None, description="Dynamic variable names used in the procedure content"
    )
    written_dynamic_variables: Optional[List[str]] = Field(
        default=None, description="Dynamic variable names written by Update state steps"
    )
    folder_parent_id: Optional[str] = Field(
        default=None,
        description="Procedure ID of the folder this procedure is placed in. None means root.",
    )
    visibility: Optional[ProcedureVisibilityOutput] = Field(
        default=None,
        description="The condition that controls if the procedure is visible to the agent in its procedure menu. None means always visible.",
    )
    has_draft: bool = Field(
        description="True when the procedure has unpublished draft changes on this branch (a newly created or edited procedure not yet published). When true, the name, type, and trigger reflect that draft."
    )
