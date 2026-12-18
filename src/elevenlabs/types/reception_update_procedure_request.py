from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ReceptionUpdateProcedureRequest(BaseModel):
    """Request model for updating an existing procedure.

    :param name: name
    :type name: str
    :param trigger: trigger
    :type trigger: str
    :param body: Step-by-step instructions, as markdown., defaults to None
    :type body: str, optional
    """

    name: str
    trigger: str
    body: Optional[str] = Field(
        default=None, description="Step-by-step instructions, as markdown."
    )
