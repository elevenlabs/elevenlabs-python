from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MediaGenerationInProgressResponseStatus = typing.Union[
    typing.Literal["pending", "generating"], typing.Any
]


class MediaGenerationInProgressResponse(BaseModel):
    """A media generation that has not finished yet.

    :param id: The unique identifier of the generation.
    :type id: str
    :param status: The lifecycle status of the generation. It ends at `completed` or `failed`.
    :type status: MediaGenerationInProgressResponseStatus
    """

    id: str = Field(description="The unique identifier of the generation.")
    status: MediaGenerationInProgressResponseStatus = Field(
        description="The lifecycle status of the generation. It ends at `completed` or `failed`."
    )
