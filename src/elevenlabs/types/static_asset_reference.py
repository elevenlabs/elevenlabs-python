from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StaticAssetReferenceType = typing.Union[typing.Literal["asset"], typing.Any]


class StaticAssetReference(BaseModel):
    """An asset uploaded via the assets API.

    :param type: type
    :type type: StaticAssetReferenceType
    :param asset_id: The ID of an asset uploaded via the assets API (`POST /v1/assets`), as returned in that response's `asset_id`.
    :type asset_id: str
    """

    type: StaticAssetReferenceType = Field(default="asset")
    asset_id: str = Field(
        description="The ID of an asset uploaded via the assets API (`POST /v1/assets`), as returned in that response's `asset_id`."
    )
