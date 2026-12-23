from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

InlineImageReferenceType = typing.Union[typing.Literal["inline_base64"], typing.Any]

InlineImageReferenceMimeType = typing.Union[
    typing.Literal["image/jpeg", "image/png", "image/webp", "image/heic", "image/heif"],
    typing.Any,
]


class InlineImageReference(BaseModel):
    """An image passed inline as base64. The image is stored as an ephemeral asset with no guaranteed retention: it may be deleted at any time after the generation completes. To keep an input and reuse it across generations, upload it via the assets API (`POST /v1/assets`) and pass an `asset` reference instead.

    :param type: type
    :type type: InlineImageReferenceType
    :param content_base_64: The media file's bytes, base64-encoded (standard alphabet). Up to 25MB decoded.
    :type content_base_64: str
    :param mime_type: The MIME type of the encoded image.
    :type mime_type: InlineImageReferenceMimeType
    """

    type: InlineImageReferenceType = Field(default="inline_base64")
    content_base_64: str = Field(
        validation_alias="content_base64",
        serialization_alias="content_base64",
        description="The media file's bytes, base64-encoded (standard alphabet). Up to 25MB decoded.",
    )
    mime_type: InlineImageReferenceMimeType = Field(
        description="The MIME type of the encoded image."
    )
