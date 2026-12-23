from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BodyCreateVoiceCollectionV1VoicesCollectionsPost(BaseModel):
    """BodyCreateVoiceCollectionV1VoicesCollectionsPost

    :param title: Title of the collection to create/update.
    :type title: str
    :param icon: Icon of the collection to create/update.
    :type icon: str
    """

    title: str = Field(description="Title of the collection to create/update.")
    icon: str = Field(description="Icon of the collection to create/update.")
