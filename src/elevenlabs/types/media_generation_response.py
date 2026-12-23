from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .media_generation_in_progress_response import MediaGenerationInProgressResponse
from .media_generation_completed_response import MediaGenerationCompletedResponse
from .media_generation_failed_response import MediaGenerationFailedResponse


# fernMode variant type for a shared-component member of MediaGenerationResponse
class MediaGenerationResponse_Pending(MediaGenerationInProgressResponse):
    pass


# fernMode variant type for a shared-component member of MediaGenerationResponse
class MediaGenerationResponse_Completed(MediaGenerationCompletedResponse):
    status: Literal["completed"] = Field(
        default="completed", description="The lifecycle status of the generation."
    )


# fernMode variant type for a shared-component member of MediaGenerationResponse
class MediaGenerationResponse_Failed(MediaGenerationFailedResponse):
    status: Literal["failed"] = Field(
        default="failed", description="The lifecycle status of the generation."
    )


# Union type for MediaGenerationResponse
# Pydantic will attempt to validate against each type in order
MediaGenerationResponse = Union[
    MediaGenerationInProgressResponse,
    MediaGenerationResponse_Completed,
    MediaGenerationResponse_Failed,
]
# TypeAdapter for runtime validation of MediaGenerationResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

MediaGenerationResponse_adapter: TypeAdapter[Any] = TypeAdapter(MediaGenerationResponse)
