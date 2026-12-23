from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MediaGenerationCreateResponseStatus = typing.Union[
    typing.Literal["pending"], typing.Any
]


class MediaGenerationCreateResponse(BaseModel):
    """A newly queued media generation; fetch the GET endpoint for the output.

    :param id: The unique identifier of the generation. Pass it to the corresponding GET endpoint to retrieve the output.
    :type id: str
    :param status: A newly created generation is always `pending`.
    :type status: MediaGenerationCreateResponseStatus
    """

    id: str = Field(
        description="The unique identifier of the generation. Pass it to the corresponding GET endpoint to retrieve the output."
    )
    status: MediaGenerationCreateResponseStatus = Field(
        default="pending", description="A newly created generation is always `pending`."
    )
