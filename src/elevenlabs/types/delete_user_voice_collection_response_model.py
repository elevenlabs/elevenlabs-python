from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DeleteUserVoiceCollectionResponseModel(BaseModel):
    """DeleteUserVoiceCollectionResponseModel

    :param collection_id: The ID of the deleted voice collection.
    :type collection_id: str
    """

    collection_id: str = Field(description="The ID of the deleted voice collection.")
