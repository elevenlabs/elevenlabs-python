from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class UpdateResellerWorkspaceRequest(BaseModel):
    """UpdateResellerWorkspaceRequest

    :param metadata: Replaces the workspace's whole metadata map; send `{}` to clear it. Omitted leaves it unchanged., defaults to None
    :type metadata: Dict[str, str], optional
    """

    metadata: Optional[Dict[str, str]] = Field(
        default=None,
        description="Replaces the workspace's whole metadata map; send `{}` to clear it. Omitted leaves it unchanged.",
    )
