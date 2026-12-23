from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AgentKnowledgeBaseRagListingEntryResponseModel(BaseModel):
    """AgentKnowledgeBaseRagListingEntryResponseModel

    :param id: ID of the document or folder.
    :type id: str
    :param name: Name of the document or folder.
    :type name: str
    :param is_folder: Whether the entry is a folder.
    :type is_folder: bool
    """

    id: str = Field(description="ID of the document or folder.")
    name: str = Field(description="Name of the document or folder.")
    is_folder: bool = Field(description="Whether the entry is a folder.")
