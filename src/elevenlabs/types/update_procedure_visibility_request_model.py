from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .procedure_visibility_input import ProcedureVisibilityInput


class UpdateProcedureVisibilityRequestModel(BaseModel):
    """UpdateProcedureVisibilityRequestModel

    :param visibility: The condition that controls if the procedure is visible to the agent in its procedure menu. Null clears it, so the procedure is always visible.
    :type visibility: ProcedureVisibilityInput
    """

    visibility: ProcedureVisibilityInput = Field(
        description="The condition that controls if the procedure is visible to the agent in its procedure menu. Null clears it, so the procedure is always visible."
    )
