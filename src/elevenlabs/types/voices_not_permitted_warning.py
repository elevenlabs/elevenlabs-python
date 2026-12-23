from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

VoicesNotPermittedWarningType = typing.Union[
    typing.Literal["voices_not_permitted"], typing.Any
]


class VoicesNotPermittedWarning(BaseModel):
    """VoicesNotPermittedWarning

    :param type: Identifies this warning; branch on it to read the other fields.
    :type type: VoicesNotPermittedWarningType
    :param speaker_ids: Speakers whose voices were not permitted for cloning. The dub used a replacement voice for each of them; all other speakers are unaffected.
    :type speaker_ids: List[str]
    :param message: Human-readable description of the warning, for display. The wording may change at any time, so we recommend branching on `type` instead.
    :type message: str
    """

    type: VoicesNotPermittedWarningType = Field(
        default="voices_not_permitted",
        description="Identifies this warning; branch on it to read the other fields.",
    )
    speaker_ids: List[str] = Field(
        description="Speakers whose voices were not permitted for cloning. The dub used a replacement voice for each of them; all other speakers are unaffected."
    )
    message: str = Field(
        description="Human-readable description of the warning, for display. The wording may change at any time, so we recommend branching on `type` instead."
    )
