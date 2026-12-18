from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class BodyUpdateDocumentV1ConvaiKnowledgeBaseDocumentationIdPatch(BaseModel):
    """BodyUpdateDocumentV1ConvaiKnowledgeBaseDocumentationIdPatch

    :param name: A custom, human-readable name for the document., defaults to None
    :type name: str, optional
    :param content: Updated content for the document. Only supported for text documents, URL documents with auto-sync disabled, and file documents that are not synced from an external source., defaults to None
    :type content: str, optional
    :param enable_auto_sync: Whether the document or folder is refreshed automatically. Only applicable to URL documents, folders, and externally-synced files. Leave unset to keep the current value., defaults to None
    :type enable_auto_sync: bool, optional
    :param auto_remove: Whether to automatically remove the document once its source is no longer available. Only applicable when auto-sync is enabled. Leave unset to keep the current value., defaults to None
    :type auto_remove: bool, optional
    :param minimum_frequency_days: Minimum frequency (in days) at which the document is refreshed. The actual interval may be shorter, never longer. Only applicable when auto-sync is enabled. Leave unset to keep the current value., defaults to None
    :type minimum_frequency_days: int, optional
    :param tighten_only: Folders only. When true, items already in the folder are only tightened to stay at least as strict as the folder, and keep any setting that is stricter than the folder's. When false, they are set to exactly the folder's auto-sync settings. Ignored for externally synced folders, whose contents always follow the folder's schedule., defaults to None
    :type tighten_only: bool, optional
    """

    name: Optional[str] = Field(
        default=None, description="A custom, human-readable name for the document."
    )
    content: Optional[str] = Field(
        default=None,
        description="Updated content for the document. Only supported for text documents, URL documents with auto-sync disabled, and file documents that are not synced from an external source.",
    )
    enable_auto_sync: Optional[bool] = Field(
        default=None,
        description="Whether the document or folder is refreshed automatically. Only applicable to URL documents, folders, and externally-synced files. Leave unset to keep the current value.",
    )
    auto_remove: Optional[bool] = Field(
        default=None,
        description="Whether to automatically remove the document once its source is no longer available. Only applicable when auto-sync is enabled. Leave unset to keep the current value.",
    )
    minimum_frequency_days: Optional[int] = Field(
        default=None,
        description="Minimum frequency (in days) at which the document is refreshed. The actual interval may be shorter, never longer. Only applicable when auto-sync is enabled. Leave unset to keep the current value.",
    )
    tighten_only: Optional[bool] = Field(
        default=None,
        description="Folders only. When true, items already in the folder are only tightened to stay at least as strict as the folder, and keep any setting that is stricter than the folder's. When false, they are set to exactly the folder's auto-sync settings. Ignored for externally synced folders, whose contents always follow the folder's schedule.",
    )
