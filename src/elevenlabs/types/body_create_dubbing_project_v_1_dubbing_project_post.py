from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel

ModelIdZero = typing.Union[
    typing.Literal["dubbing_v1", "dubbing_v2", "dubbing_v2.5"], typing.Any
]


# Union type for BodyCreateDubbingProjectV1DubbingProjectPostModelId
# Pydantic will attempt to validate against each type in order
BodyCreateDubbingProjectV1DubbingProjectPostModelId = Union[str, str]
# TypeAdapter for runtime validation of BodyCreateDubbingProjectV1DubbingProjectPostModelId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

BodyCreateDubbingProjectV1DubbingProjectPostModelId_adapter: TypeAdapter[Any] = (
    TypeAdapter(BodyCreateDubbingProjectV1DubbingProjectPostModelId)
)


class BodyCreateDubbingProjectV1DubbingProjectPost(BaseModel):
    """BodyCreateDubbingProjectV1DubbingProjectPost

    :param file: The source media file to dub: an audio or video file of at most 3 GiB. Provide this or `source_url`, not both., defaults to None
    :type file: bytes, optional
    :param source_url: Public HTTP(S) URL the source media is fetched from server-side, subject to the same size and format limits as an upload. Provide this or `file`, not both., defaults to None
    :type source_url: str, optional
    :param reference: Optional free-form string (at most 500 characters) to identify the project on your end. Stored and echoed back verbatim; it does not affect the dub., defaults to None
    :type reference: str, optional
    :param source_language: BCP-47 language tag of the source media; must be a language the transcription model supports. Any region or script subtag is ignored, since transcription is per-language. Omit to auto-detect., defaults to None
    :type source_language: str, optional
    :param model_id: Dubbing model (`dubbing_v1`, `dubbing_v2` or `dubbing_v2.5`) every language target of this project is dubbed with. Defaults to `dubbing_v2.5`. Fixed at create time — the source is prepared for this model, so neither the project nor an individual target can change it later., defaults to None
    :type model_id: BodyCreateDubbingProjectV1DubbingProjectPostModelId, optional
    :param keyterms: Key terms to bias transcription and translation toward (for example, product or brand names). At most 1,000 terms; each term at most 50 characters and 5 words; the characters `<>{}[]\\` are not allowed. Terms are trimmed and deduplicated. Repeat the field once per term, or pass a single JSON array., defaults to None
    :type keyterms: List[str], optional
    :param webhook_ids: IDs of workspace webhooks to notify as this project progresses — the alternative to polling, and what we recommend. Each receives a `dubbing_project_ready` or `dubbing_project_failed` event for the project, and a `dubbing_language_completed` or `dubbing_language_failed` event for every language under it; `dubbing_language_completed` carries the output download URLs. At most 3 IDs, each already configured in your workspace — see [Webhooks](https://elevenlabs.io/docs/eleven-api/resources/webhooks) for how to create one and verify its signature. Repeat the field once per ID, or pass a single JSON array or comma-separated string. Delivery is best-effort and can repeat, so we recommend handling events idempotently., defaults to None
    :type webhook_ids: List[str], optional
    :param target_language: Optional shortcut: also create a language target in this BCP-47 language, queued to start once the project is ready — equivalent to creating the project and then creating one language target. Must be one of the [languages the dubbing model supports](https://elevenlabs.io/docs/help-center/product/dubbing/which-languages-are-supported-in-dubbing), and a region-qualified tag must be one of the supported dialects. This is the first language target, so it consumes the project's minimum charge rather than adding to it. Its ID is returned in `language_ids`., defaults to None
    :type target_language: str, optional
    :param priority: Queue priority of this project, from 0 (lowest, the default) to 9 (highest). When your workspace has more dubbing work waiting than its concurrency limit allows, waiting work from higher-priority projects on the same model starts first; work of equal priority starts in the order it was submitted. It only reorders your own waiting work (shared by all workspaces under one consolidated billing account), and does not affect work already running, cost, or your place relative to other accounts., defaults to None
    :type priority: int, optional
    :param transcript: Enterprise only. Optional JSON transcript to use instead of transcribing the source: a `{"segments": [...]}` document, at most 20,000 segments and 4 MiB. See [Bring your own transcript](https://elevenlabs.io/docs/eleven-api/guides/how-to/dubbing/bring-your-own-transcript) for the segment fields and their constraints. `source_language` is required whenever a transcript is provided. If any segment carries a `translation`, `target_language` is required and every segment must carry one; those translations seed the target created via `target_language`, which then skips machine translation., defaults to None
    :type transcript: bytes, optional
    """

    file: Optional[bytes] = Field(
        default=None,
        description="The source media file to dub: an audio or video file of at most 3 GiB. Provide this or `source_url`, not both.",
    )
    source_url: Optional[str] = Field(
        default=None,
        description="Public HTTP(S) URL the source media is fetched from server-side, subject to the same size and format limits as an upload. Provide this or `file`, not both.",
    )
    reference: Optional[str] = Field(
        default=None,
        description="Optional free-form string (at most 500 characters) to identify the project on your end. Stored and echoed back verbatim; it does not affect the dub.",
    )
    source_language: Optional[str] = Field(
        default=None,
        description="BCP-47 language tag of the source media; must be a language the transcription model supports. Any region or script subtag is ignored, since transcription is per-language. Omit to auto-detect.",
    )
    model_id: Optional[BodyCreateDubbingProjectV1DubbingProjectPostModelId] = Field(
        default=None,
        description="Dubbing model (`dubbing_v1`, `dubbing_v2` or `dubbing_v2.5`) every language target of this project is dubbed with. Defaults to `dubbing_v2.5`. Fixed at create time — the source is prepared for this model, so neither the project nor an individual target can change it later.",
    )
    keyterms: Optional[List[str]] = Field(
        default=None,
        description="Key terms to bias transcription and translation toward (for example, product or brand names). At most 1,000 terms; each term at most 50 characters and 5 words; the characters `<>{}[]\\` are not allowed. Terms are trimmed and deduplicated. Repeat the field once per term, or pass a single JSON array.",
    )
    webhook_ids: Optional[List[str]] = Field(
        default=None,
        description="IDs of workspace webhooks to notify as this project progresses — the alternative to polling, and what we recommend. Each receives a `dubbing_project_ready` or `dubbing_project_failed` event for the project, and a `dubbing_language_completed` or `dubbing_language_failed` event for every language under it; `dubbing_language_completed` carries the output download URLs. At most 3 IDs, each already configured in your workspace — see [Webhooks](https://elevenlabs.io/docs/eleven-api/resources/webhooks) for how to create one and verify its signature. Repeat the field once per ID, or pass a single JSON array or comma-separated string. Delivery is best-effort and can repeat, so we recommend handling events idempotently.",
    )
    target_language: Optional[str] = Field(
        default=None,
        description="Optional shortcut: also create a language target in this BCP-47 language, queued to start once the project is ready — equivalent to creating the project and then creating one language target. Must be one of the [languages the dubbing model supports](https://elevenlabs.io/docs/help-center/product/dubbing/which-languages-are-supported-in-dubbing), and a region-qualified tag must be one of the supported dialects. This is the first language target, so it consumes the project's minimum charge rather than adding to it. Its ID is returned in `language_ids`.",
    )
    priority: Optional[int] = Field(
        default=None,
        description="Queue priority of this project, from 0 (lowest, the default) to 9 (highest). When your workspace has more dubbing work waiting than its concurrency limit allows, waiting work from higher-priority projects on the same model starts first; work of equal priority starts in the order it was submitted. It only reorders your own waiting work (shared by all workspaces under one consolidated billing account), and does not affect work already running, cost, or your place relative to other accounts.",
    )
    transcript: Optional[bytes] = Field(
        default=None,
        description='Enterprise only. Optional JSON transcript to use instead of transcribing the source: a `{"segments": [...]}` document, at most 20,000 segments and 4 MiB. See [Bring your own transcript](https://elevenlabs.io/docs/eleven-api/guides/how-to/dubbing/bring-your-own-transcript) for the segment fields and their constraints. `source_language` is required whenever a transcript is provided. If any segment carries a `translation`, `target_language` is required and every segment must carry one; those translations seed the target created via `target_language`, which then skips machine translation.',
    )
