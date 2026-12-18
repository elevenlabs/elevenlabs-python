from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .user_voice_collection_response_model import UserVoiceCollectionResponseModel


class GetUserVoiceCollectionsResponseModel(BaseModel):
    """GetUserVoiceCollectionsResponseModel

    :param collections: The voice collections the caller can access, sorted by title.
    :type collections: List[UserVoiceCollectionResponseModel]
    """

    collections: List[UserVoiceCollectionResponseModel] = Field(
        description="The voice collections the caller can access, sorted by title."
    )
