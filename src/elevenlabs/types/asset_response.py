from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AssetResponse(BaseModel):
    """The public Asset object.

    :param asset_id: Unique identifier for the asset.
    :type asset_id: str
    :param name: Display name of the asset.
    :type name: str
    :param mime_type: MIME type of the uploaded file (e.g. `audio/mpeg`).
    :type mime_type: str
    :param created_at_unix: Unix timestamp (seconds) the asset was created.
    :type created_at_unix: int
    :param content_url: Signed URL to fetch the asset's content. May be `null` if the asset has not finished processing. Do not rely on it being valid for more than 1 hour; fetch the asset again for a fresh URL.
    :type content_url: str
    """

    asset_id: str = Field(description="Unique identifier for the asset.")
    name: str = Field(description="Display name of the asset.")
    mime_type: str = Field(
        description="MIME type of the uploaded file (e.g. `audio/mpeg`)."
    )
    created_at_unix: int = Field(
        description="Unix timestamp (seconds) the asset was created."
    )
    content_url: Optional[str] = Field(
        description="Signed URL to fetch the asset's content. May be `null` if the asset has not finished processing. Do not rely on it being valid for more than 1 hour; fetch the asset again for a fresh URL."
    )
