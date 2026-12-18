from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class OpenAiTracingConfiguration(BaseModel):
    """Only ``group_id`` is acted on; ``workflow_name`` and ``metadata`` are kept so the echoed session matches the request.

    :param group_id: Adds conversation to the group (case-insensitive, up to 64 chars)., defaults to None
    :type group_id: str, optional
    :param workflow_name: workflow_name, defaults to None
    :type workflow_name: str, optional
    :param metadata: metadata, defaults to None
    :type metadata: Dict[str, Any], optional
    """

    group_id: Optional[str] = Field(
        default=None,
        description="Adds conversation to the group (case-insensitive, up to 64 chars).",
    )
    workflow_name: Optional[str] = Field(default=None)
    metadata: Optional[Dict[str, Any]] = Field(default=None)
