from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BodySmbUploadKnowledgeSource(BaseModel):
    """BodySmbUploadKnowledgeSource

    :param file: The document the receptionist should learn from.
    :type file: bytes
    """

    file: bytes = Field(description="The document the receptionist should learn from.")
