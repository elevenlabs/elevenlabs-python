from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UserVoiceCollectionResponseModelPermissionOnResource = typing.Union[
    typing.Literal["admin", "editor", "commenter", "viewer"], typing.Any
]


class UserVoiceCollectionResponseModel(BaseModel):
    """UserVoiceCollectionResponseModel

    :param collection_id: The ID of the voice collection.
    :type collection_id: str
    :param title: The title of the voice collection.
    :type title: str
    :param icon: The icon of the voice collection.
    :type icon: str
    :param permission_on_resource: The caller's access role on the voice collection.
    :type permission_on_resource: UserVoiceCollectionResponseModelPermissionOnResource
    """

    collection_id: str = Field(description="The ID of the voice collection.")
    title: str = Field(description="The title of the voice collection.")
    icon: str = Field(description="The icon of the voice collection.")
    permission_on_resource: UserVoiceCollectionResponseModelPermissionOnResource = (
        Field(description="The caller's access role on the voice collection.")
    )
