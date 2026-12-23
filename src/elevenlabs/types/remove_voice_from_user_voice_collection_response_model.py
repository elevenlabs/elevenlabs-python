from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RemoveVoiceFromUserVoiceCollectionResponseModel(BaseModel):
    """RemoveVoiceFromUserVoiceCollectionResponseModel

    :param collection_id: The ID of the voice collection.
    :type collection_id: str
    :param voice_id: The ID of the voice that was removed.
    :type voice_id: str
    """

    collection_id: str = Field(description="The ID of the voice collection.")
    voice_id: str = Field(description="The ID of the voice that was removed.")
