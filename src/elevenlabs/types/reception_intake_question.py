from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .intake_question_kind import IntakeQuestionKind


class ReceptionIntakeQuestion(BaseModel):
    """A question the receptionist asks before booking or ordering this item.

    :param id: Stable identifier referenced by stored answers. Survives label edits so history stays attributable to the right question., defaults to None
    :type id: str, optional
    :param label: label
    :type label: str
    :param kind: Answer shape for a per-item intake question., defaults to None
    :type kind: IntakeQuestionKind, optional
    :param options: Allowed answers for `kind='choice'`. Must be empty for the other kinds., defaults to None
    :type options: List[str], optional
    :param required: Enforced on the booking page. On calls the receptionist asks, but still books if the caller won't answer., defaults to None
    :type required: bool, optional
    :param is_active: Retired questions are deactivated rather than deleted, so answers already stored against them keep resolving., defaults to None
    :type is_active: bool, optional
    """

    id: Optional[str] = Field(
        default=None,
        description="Stable identifier referenced by stored answers. Survives label edits so history stays attributable to the right question.",
    )
    label: str
    kind: Optional[IntakeQuestionKind] = Field(
        default=None, description="Answer shape for a per-item intake question."
    )
    options: Optional[List[str]] = Field(
        default=None,
        description="Allowed answers for `kind='choice'`. Must be empty for the other kinds.",
    )
    required: Optional[bool] = Field(
        default=None,
        description="Enforced on the booking page. On calls the receptionist asks, but still books if the caller won't answer.",
    )
    is_active: Optional[bool] = Field(
        default=None,
        description="Retired questions are deactivated rather than deleted, so answers already stored against them keep resolving.",
    )
