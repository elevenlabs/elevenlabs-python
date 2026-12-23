from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ProcedureVersionRef(BaseModel):
    """ProcedureVersionRef

    :param procedure_id: Procedure ID
    :type procedure_id: str
    :param version_id: Version ID of the procedure version.
    :type version_id: str
    """

    procedure_id: str = Field(description="Procedure ID")
    version_id: str = Field(description="Version ID of the procedure version.")
