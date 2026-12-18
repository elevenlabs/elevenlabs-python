from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class BodyUpdateVoiceCollectionV1VoicesCollectionsCollectionIdPatch(BaseModel):
    """BodyUpdateVoiceCollectionV1VoicesCollectionsCollectionIdPatch

    :param title: Title of the collection to create/update., defaults to None
    :type title: str, optional
    :param icon: Icon of the collection to create/update., defaults to None
    :type icon: str, optional
    """

    title: Optional[str] = Field(
        default=None, description="Title of the collection to create/update."
    )
    icon: Optional[str] = Field(
        default=None, description="Icon of the collection to create/update."
    )
