from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .dubbing_voice_settings import DubbingVoiceSettings
from .dubbing_language_outputs import DubbingLanguageOutputs
from .dubbing_error_response import DubbingErrorResponse
from .voices_not_permitted_warning import VoicesNotPermittedWarning

DubbingLanguageResponseStatus = typing.Union[
    typing.Literal["queued", "processing", "completed", "stale", "failed"], typing.Any
]


class DubbingLanguageResponse(BaseModel):
    """DubbingLanguageResponse

    :param language_id: Unique identifier of the language target.
    :type language_id: str
    :param project_id: Identifier of the parent dubbing project.
    :type project_id: str
    :param target_language: BCP-47 language tag this target is dubbed into.
    :type target_language: str
    :param status: Lifecycle status: `queued` (waiting on the project to be ready, or on a worker), `processing` while it is being dubbed, `completed` once its output is available, `stale` when the transcript changed after the output was produced, or `failed`.
    :type status: DubbingLanguageResponseStatus
    :param model_id: Dubbing model this target is dubbed with, inherited from the project and not selectable per language., defaults to None
    :type model_id: str, optional
    :param voice_settings: Voice settings applied to every speaker in this language. Null on V1 models when none were set, where the strength is chosen per language pair., defaults to None
    :type voice_settings: DubbingVoiceSettings, optional
    :param outputs: Signed output URLs; null until the target has produced an output (present once `completed`, and kept while `stale` — compare `output_revision` against `revision` to tell whether the output is up to date)., defaults to None
    :type outputs: DubbingLanguageOutputs, optional
    :param revision: Monotonic counter incremented whenever this target's transcript changes (a source edit affecting it, or an edit to its translation).
    :type revision: int
    :param output_revision: The `revision` the current dubbed output was generated from; equal to `revision` when up to date, and lower when `stale`. This is null until a generation has completed., defaults to None
    :type output_revision: int, optional
    :param error: Why this language failed; null unless `status` is `failed`, and also null for the few languages that failed before failure reporting was introduced. A code of `project_failed` means the parent project failed, so read the project for the underlying cause., defaults to None
    :type error: DubbingErrorResponse, optional
    :param warnings: Non-fatal conditions raised while dubbing this language, empty when there are none. Reflects the latest generation. Conditions raised while preparing the source are reported on the project instead., defaults to None
    :type warnings: List[VoicesNotPermittedWarning], optional
    :param created_at: When the language target was created.
    :type created_at: str
    :param updated_at: When the language target was last updated.
    :type updated_at: str
    """

    language_id: str = Field(description="Unique identifier of the language target.")
    project_id: str = Field(description="Identifier of the parent dubbing project.")
    target_language: str = Field(
        description="BCP-47 language tag this target is dubbed into."
    )
    status: DubbingLanguageResponseStatus = Field(
        description="Lifecycle status: `queued` (waiting on the project to be ready, or on a worker), `processing` while it is being dubbed, `completed` once its output is available, `stale` when the transcript changed after the output was produced, or `failed`."
    )
    model_id: Optional[str] = Field(
        default=None,
        description="Dubbing model this target is dubbed with, inherited from the project and not selectable per language.",
    )
    voice_settings: Optional[DubbingVoiceSettings] = Field(
        default=None,
        description="Voice settings applied to every speaker in this language. Null on V1 models when none were set, where the strength is chosen per language pair.",
    )
    outputs: Optional[DubbingLanguageOutputs] = Field(
        default=None,
        description="Signed output URLs; null until the target has produced an output (present once `completed`, and kept while `stale` — compare `output_revision` against `revision` to tell whether the output is up to date).",
    )
    revision: int = Field(
        description="Monotonic counter incremented whenever this target's transcript changes (a source edit affecting it, or an edit to its translation)."
    )
    output_revision: Optional[int] = Field(
        default=None,
        description="The `revision` the current dubbed output was generated from; equal to `revision` when up to date, and lower when `stale`. This is null until a generation has completed.",
    )
    error: Optional[DubbingErrorResponse] = Field(
        default=None,
        description="Why this language failed; null unless `status` is `failed`, and also null for the few languages that failed before failure reporting was introduced. A code of `project_failed` means the parent project failed, so read the project for the underlying cause.",
    )
    warnings: Optional[List[VoicesNotPermittedWarning]] = Field(
        default=None,
        description="Non-fatal conditions raised while dubbing this language, empty when there are none. Reflects the latest generation. Conditions raised while preparing the source are reported on the project instead.",
    )
    created_at: str = Field(description="When the language target was created.")
    updated_at: str = Field(description="When the language target was last updated.")
