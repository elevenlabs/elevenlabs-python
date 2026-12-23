from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class TriggeredGuardrailProcedureModel(BaseModel):
    """The procedure that defines a triggered guardrail.

    :param procedure_id: procedure_id
    :type procedure_id: str
    :param version_id: The procedure version the guardrail came from. Not set for draft procedures., defaults to None
    :type version_id: str, optional
    :param procedure_name: The procedure's name in that version. It can change between versions., defaults to None
    :type procedure_name: str, optional
    """

    procedure_id: str
    version_id: Optional[str] = Field(
        default=None,
        description="The procedure version the guardrail came from. Not set for draft procedures.",
    )
    procedure_name: Optional[str] = Field(
        default=None,
        description="The procedure's name in that version. It can change between versions.",
    )
