from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

InlineBase64ReferenceType = typing.Union[typing.Literal["inline_base64"], typing.Any]

InlineBase64ReferenceMimeType = typing.Union[
    typing.Literal[
        "image/jpeg",
        "image/png",
        "image/webp",
        "image/heic",
        "image/heif",
        "audio/mpeg",
        "audio/wav",
        "video/mp4",
        "video/quicktime",
        "video/webm",
    ],
    typing.Any,
]


class InlineBase64Reference(BaseModel):
    """Media passed inline as base64. Stored as an ephemeral asset with no guaranteed retention. To keep an input and reuse it, upload via ``POST /v1/assets`` and pass an ``asset`` reference instead.

    :param type: type
    :type type: InlineBase64ReferenceType
    :param content_base_64: The media file's bytes, base64-encoded (standard alphabet). Up to 25MB decoded.
    :type content_base_64: str
    :param mime_type: The MIME type of the encoded media.
    :type mime_type: InlineBase64ReferenceMimeType
    """

    type: InlineBase64ReferenceType = Field(default="inline_base64")
    content_base_64: str = Field(
        validation_alias="content_base64",
        serialization_alias="content_base64",
        description="The media file's bytes, base64-encoded (standard alphabet). Up to 25MB decoded.",
    )
    mime_type: InlineBase64ReferenceMimeType = Field(
        description="The MIME type of the encoded media."
    )
