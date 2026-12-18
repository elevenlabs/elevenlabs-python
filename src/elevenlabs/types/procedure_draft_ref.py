from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ProcedureDraftRef(BaseModel):
    """ProcedureDraftRef

    :param procedure_id: Procedure ID
    :type procedure_id: str
    :param version_id: version_id, defaults to None
    :type version_id: Any, optional
    """

    procedure_id: str = Field(description="Procedure ID")
    version_id: Optional[Any] = Field(default=None)
