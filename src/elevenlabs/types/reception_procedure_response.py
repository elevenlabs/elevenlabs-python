from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ReceptionProcedureResponse(BaseModel):
    """A stored procedure plus whether the receptionist can actually run it.

    :param name: name
    :type name: str
    :param trigger: trigger
    :type trigger: str
    :param body: Step-by-step instructions, as markdown., defaults to None
    :type body: str, optional
    :param id: ID of the procedure., defaults to None
    :type id: str, optional
    :param created_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type created_at_unix: int, optional
    :param updated_at_unix: When the procedure was last edited, as a Unix timestamp in seconds; unset until its first edit., defaults to None
    :type updated_at_unix: int, optional
    :param source_key: Set when the procedure was copied from an integration's template; null for procedures you create., defaults to None
    :type source_key: str, optional
    :param missing_tools: Tool API names the steps point at that the receptionist does not have. While non-empty the procedure is left off calls., defaults to None
    :type missing_tools: List[str], optional
    """

    name: str
    trigger: str
    body: Optional[str] = Field(
        default=None, description="Step-by-step instructions, as markdown."
    )
    id: Optional[str] = Field(default=None, description="ID of the procedure.")
    created_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
    updated_at_unix: Optional[int] = Field(
        default=None,
        description="When the procedure was last edited, as a Unix timestamp in seconds; unset until its first edit.",
    )
    source_key: Optional[str] = Field(
        default=None,
        description="Set when the procedure was copied from an integration's template; null for procedures you create.",
    )
    missing_tools: Optional[List[str]] = Field(
        default=None,
        description="Tool API names the steps point at that the receptionist does not have. While non-empty the procedure is left off calls.",
    )
