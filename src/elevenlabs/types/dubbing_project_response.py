from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .dubbing_source_media_info import DubbingSourceMediaInfo
from .dubbing_error_response import DubbingErrorResponse
from .voices_not_permitted_warning import VoicesNotPermittedWarning
from .lyrics_not_permitted_warning import LyricsNotPermittedWarning

DubbingProjectResponseStatus = typing.Union[
    typing.Literal["queued", "preparing", "processing", "ready", "failed", "rejected"],
    typing.Any,
]


# fernMode variant type for a shared-component member of DubbingProjectResponseWarningsItem
class DubbingProjectResponseWarningsItem_VoicesNotPermitted(VoicesNotPermittedWarning):
    type: Literal["voices_not_permitted"] = Field(
        default="voices_not_permitted",
        description="Identifies this warning; branch on it to read the other fields.",
    )


# fernMode variant type for a shared-component member of DubbingProjectResponseWarningsItem
class DubbingProjectResponseWarningsItem_LyricsNotPermitted(LyricsNotPermittedWarning):
    type: Literal["lyrics_not_permitted"] = Field(
        default="lyrics_not_permitted",
        description="Identifies this warning; branch on it to read the other fields.",
    )


# Union type for DubbingProjectResponseWarningsItem
# Pydantic selects the member by the value of its "type" field
DubbingProjectResponseWarningsItem = Annotated[
    Union[
        DubbingProjectResponseWarningsItem_VoicesNotPermitted,
        DubbingProjectResponseWarningsItem_LyricsNotPermitted,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of DubbingProjectResponseWarningsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DubbingProjectResponseWarningsItem_adapter: TypeAdapter[Any] = TypeAdapter(
    DubbingProjectResponseWarningsItem
)


class DubbingProjectResponse(BaseModel):
    """DubbingProjectResponse

    :param project_id: Unique identifier of the dubbing project.
    :type project_id: str
    :param status: Lifecycle status of the project: `queued` before the source is picked up, `preparing` while it is transcribed, `ready` once transcription is done and language targets can start, `failed`, or `rejected` when content moderation flagged the source. A project is never reported as `processing` — that value belongs to language targets.
    :type status: DubbingProjectResponseStatus
    :param reference: The free-form string you supplied as `reference` when creating the project, or null if you supplied none., defaults to None
    :type reference: str, optional
    :param source_language: BCP-47 language tag of the source media (null if auto-detected)., defaults to None
    :type source_language: str, optional
    :param model_id: Dubbing model every language target of this project is dubbed with. Fixed at create time and not selectable per language., defaults to None
    :type model_id: str, optional
    :param media: Source media metadata, populated once the source has been fetched and decoded (shortly after create, before the project is `ready`); null until then., defaults to None
    :type media: DubbingSourceMediaInfo, optional
    :param language_ids: Identifiers of the language targets under this project. Populated when a single project is fetched, and on create when `target_language` creates one. Always empty in list responses — list the project's language targets instead., defaults to None
    :type language_ids: List[str], optional
    :param webhook_ids: IDs of the workspace webhooks notified as this project and its languages reach `ready`, `completed`, or `failed`., defaults to None
    :type webhook_ids: List[str], optional
    :param revision: Monotonic counter incremented whenever the source transcript is edited (segment add/edit/delete).
    :type revision: int
    :param error: Why the project failed; null unless `status` is `failed`. Also null for the few projects that failed before failure reporting was introduced., defaults to None
    :type error: DubbingErrorResponse, optional
    :param warnings: Non-fatal conditions raised while preparing the source, empty when there are none. Reflects the latest preparation. Conditions raised while dubbing a particular language are reported on that language instead., defaults to None
    :type warnings: List[DubbingProjectResponseWarningsItem], optional
    :param created_at: When the project was created.
    :type created_at: str
    :param updated_at: When the project was last updated.
    :type updated_at: str
    """

    project_id: str = Field(description="Unique identifier of the dubbing project.")
    status: DubbingProjectResponseStatus = Field(
        description="Lifecycle status of the project: `queued` before the source is picked up, `preparing` while it is transcribed, `ready` once transcription is done and language targets can start, `failed`, or `rejected` when content moderation flagged the source. A project is never reported as `processing` — that value belongs to language targets."
    )
    reference: Optional[str] = Field(
        default=None,
        description="The free-form string you supplied as `reference` when creating the project, or null if you supplied none.",
    )
    source_language: Optional[str] = Field(
        default=None,
        description="BCP-47 language tag of the source media (null if auto-detected).",
    )
    model_id: Optional[str] = Field(
        default=None,
        description="Dubbing model every language target of this project is dubbed with. Fixed at create time and not selectable per language.",
    )
    media: Optional[DubbingSourceMediaInfo] = Field(
        default=None,
        description="Source media metadata, populated once the source has been fetched and decoded (shortly after create, before the project is `ready`); null until then.",
    )
    language_ids: Optional[List[str]] = Field(
        default=None,
        description="Identifiers of the language targets under this project. Populated when a single project is fetched, and on create when `target_language` creates one. Always empty in list responses — list the project's language targets instead.",
    )
    webhook_ids: Optional[List[str]] = Field(
        default=None,
        description="IDs of the workspace webhooks notified as this project and its languages reach `ready`, `completed`, or `failed`.",
    )
    revision: int = Field(
        description="Monotonic counter incremented whenever the source transcript is edited (segment add/edit/delete)."
    )
    error: Optional[DubbingErrorResponse] = Field(
        default=None,
        description="Why the project failed; null unless `status` is `failed`. Also null for the few projects that failed before failure reporting was introduced.",
    )
    warnings: Optional[List[DubbingProjectResponseWarningsItem]] = Field(
        default=None,
        description="Non-fatal conditions raised while preparing the source, empty when there are none. Reflects the latest preparation. Conditions raised while dubbing a particular language are reported on that language instead.",
    )
    created_at: str = Field(description="When the project was created.")
    updated_at: str = Field(description="When the project was last updated.")
