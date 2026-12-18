from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BodyUploadAssetV1AssetsPost(BaseModel):
    """BodyUploadAssetV1AssetsPost

    :param asset: The file to upload.
    :type asset: bytes
    :param name: Display name for the asset.
    :type name: str
    """

    asset: bytes = Field(description="The file to upload.")
    name: str = Field(description="Display name for the asset.")
