from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .procedure_type import ProcedureType
from .procedure_visibility_input import ProcedureVisibilityInput


class CreateProcedureRequestModel(BaseModel):
    """CreateProcedureRequestModel

    :param name: Procedure name, defaults to None
    :type name: str, optional
    :param content: Initial procedure content, defaults to None
    :type content: str, optional
    :param type: type, defaults to None
    :type type: ProcedureType, optional
    :param trigger: When the agent should use this procedure. Empty string means this is a sub-procedure that should only start when another procedure references it. Omit this field (or send null) to keep the stored trigger, which is empty on create. Send `""` to clear it. `description` is accepted as an alias., defaults to None
    :type trigger: str, optional
    :param folder_parent_id: Procedure ID of the folder to create this procedure in, or null for root., defaults to None
    :type folder_parent_id: str, optional
    :param visibility: The condition that controls if the procedure is visible to the agent in its procedure menu. None means always visible., defaults to None
    :type visibility: ProcedureVisibilityInput, optional
    """

    name: Optional[str] = Field(default=None, description="Procedure name")
    content: Optional[str] = Field(
        default=None, description="Initial procedure content"
    )
    type: Optional[ProcedureType] = Field(default=None)
    trigger: Optional[str] = Field(
        default=None,
        description='When the agent should use this procedure. Empty string means this is a sub-procedure that should only start when another procedure references it. Omit this field (or send null) to keep the stored trigger, which is empty on create. Send `""` to clear it. `description` is accepted as an alias.',
    )
    folder_parent_id: Optional[str] = Field(
        default=None,
        description="Procedure ID of the folder to create this procedure in, or null for root.",
    )
    visibility: Optional[ProcedureVisibilityInput] = Field(
        default=None,
        description="The condition that controls if the procedure is visible to the agent in its procedure menu. None means always visible.",
    )
