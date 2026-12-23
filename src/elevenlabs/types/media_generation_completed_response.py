from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MediaGenerationCompletedResponseStatus = typing.Union[
    typing.Literal["completed"], typing.Any
]


class MediaGenerationCompletedResponse(BaseModel):
    """A completed media generation and its output.

    :param id: The unique identifier of the generation.
    :type id: str
    :param status: The lifecycle status of the generation.
    :type status: MediaGenerationCompletedResponseStatus
    :param content_url: A signed URL to download the generated media from. It expires about an hour after this response is returned; fetch the generation again for a fresh URL.
    :type content_url: str
    :param content_mime_type: The MIME type of the generated media.
    :type content_mime_type: str
    """

    id: str = Field(description="The unique identifier of the generation.")
    status: MediaGenerationCompletedResponseStatus = Field(
        default="completed", description="The lifecycle status of the generation."
    )
    content_url: str = Field(
        description="A signed URL to download the generated media from. It expires about an hour after this response is returned; fetch the generation again for a fresh URL."
    )
    content_mime_type: str = Field(description="The MIME type of the generated media.")
