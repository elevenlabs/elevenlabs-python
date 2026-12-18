from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class DubbingLanguageOutputs(BaseModel):
    """Signed, time-limited download URLs for a language target's outputs.

    :param lossless_audio: Signed URL for the dubbed lossless audio track, in FLAC. The link is valid for at least one hour after it is issued; re-read the language target for a fresh one., defaults to None
    :type lossless_audio: str, optional
    :param subtitles: Signed URL for the translated lines as WebVTT subtitles, timed to the source speech. Null when none are available, such as for languages dubbed before subtitles were produced. The link is valid for at least one hour after it is issued., defaults to None
    :type subtitles: str, optional
    """

    lossless_audio: Optional[str] = Field(
        default=None,
        description="Signed URL for the dubbed lossless audio track, in FLAC. The link is valid for at least one hour after it is issued; re-read the language target for a fresh one.",
    )
    subtitles: Optional[str] = Field(
        default=None,
        description="Signed URL for the translated lines as WebVTT subtitles, timed to the source speech. Null when none are available, such as for languages dubbed before subtitles were produced. The link is valid for at least one hour after it is issued.",
    )
