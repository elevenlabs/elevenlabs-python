from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .procedure_type import ProcedureType
from .procedure_visibility_output import ProcedureVisibilityOutput


class ProcedureDraftResponseModel(BaseModel):
    """ProcedureDraftResponseModel

    :param procedure_id: Procedure ID
    :type procedure_id: str
    :param name: Procedure name
    :type name: str
    :param content: Procedure content
    :type content: str
    :param type: type
    :type type: ProcedureType
    :param trigger: When the agent should use this procedure. Empty string means this is a sub-procedure that should only start when another procedure references it., defaults to None
    :type trigger: str, optional
    :param folder_parent_id: Procedure ID of the folder this procedure is placed in. None means root., defaults to None
    :type folder_parent_id: str, optional
    :param visibility: The condition that controls if the procedure is visible to the agent in its procedure menu. None means always visible., defaults to None
    :type visibility: ProcedureVisibilityOutput, optional
    """

    procedure_id: str = Field(description="Procedure ID")
    name: str = Field(description="Procedure name")
    content: str = Field(description="Procedure content")
    type: ProcedureType
    trigger: Optional[str] = Field(
        default=None,
        description="When the agent should use this procedure. Empty string means this is a sub-procedure that should only start when another procedure references it.",
    )
    folder_parent_id: Optional[str] = Field(
        default=None,
        description="Procedure ID of the folder this procedure is placed in. None means root.",
    )
    visibility: Optional[ProcedureVisibilityOutput] = Field(
        default=None,
        description="The condition that controls if the procedure is visible to the agent in its procedure menu. None means always visible.",
    )
