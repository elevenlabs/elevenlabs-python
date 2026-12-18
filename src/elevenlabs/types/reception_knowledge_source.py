from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .knowledge_source_type import KnowledgeSourceType
from .knowledge_source_status import KnowledgeSourceStatus
from .ingest_failure import IngestFailure


class ReceptionKnowledgeSource(BaseModel):
    """A file or web page the receptionists learn from.

    :param source_type: Type of knowledge source., defaults to None
    :type source_type: KnowledgeSourceType, optional
    :param source_url: The page or site URL for 'url' sources., defaults to None
    :type source_url: str, optional
    :param last_scraped_at_unix: When the URL was last read, as a Unix timestamp in seconds., defaults to None
    :type last_scraped_at_unix: int, optional
    :param original_filename: The uploaded file's name for 'file' sources; empty for URLs., defaults to None
    :type original_filename: str, optional
    :param content_type: The uploaded file's MIME type; empty for URLs., defaults to None
    :type content_type: str, optional
    :param file_size_bytes: The uploaded file's size in bytes; 0 for URLs., defaults to None
    :type file_size_bytes: int, optional
    :param status: Processing status for knowledge sources. - `processing`: the file or site is being read. - `ready`: done; the results are available. - `error`: it failed and can be retried. See `progress` for detail., defaults to None
    :type status: KnowledgeSourceStatus, optional
    :param error_message: Why processing failed, when status is 'error'., defaults to None
    :type error_message: str, optional
    :param failure_reason: Machine-readable cause of the failure, when status is 'error'., defaults to None
    :type failure_reason: IngestFailure, optional
    :param crawl_entire_site: Whether the whole site was crawled rather than the single page at source_url., defaults to None
    :type crawl_entire_site: bool, optional
    :param scraped_pages_count: How many pages were read for 'url' sources., defaults to None
    :type scraped_pages_count: int, optional
    :param content_preview: A short plain-text preview of the content., defaults to None
    :type content_preview: str, optional
    :param processing_started_at_unix: When processing started, as a Unix timestamp in seconds., defaults to None
    :type processing_started_at_unix: int, optional
    :param id: The knowledge source's ID.
    :type id: str
    :param created_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type created_at_unix: int, optional
    :param updated_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type updated_at_unix: int, optional
    """

    source_type: Optional[KnowledgeSourceType] = Field(
        default=None, description="Type of knowledge source."
    )
    source_url: Optional[str] = Field(
        default=None, description="The page or site URL for 'url' sources."
    )
    last_scraped_at_unix: Optional[int] = Field(
        default=None,
        description="When the URL was last read, as a Unix timestamp in seconds.",
    )
    original_filename: Optional[str] = Field(
        default=None,
        description="The uploaded file's name for 'file' sources; empty for URLs.",
    )
    content_type: Optional[str] = Field(
        default=None, description="The uploaded file's MIME type; empty for URLs."
    )
    file_size_bytes: Optional[int] = Field(
        default=None, description="The uploaded file's size in bytes; 0 for URLs."
    )
    status: Optional[KnowledgeSourceStatus] = Field(
        default=None,
        description="Processing status for knowledge sources. - `processing`: the file or site is being read. - `ready`: done; the results are available. - `error`: it failed and can be retried. See `progress` for detail.",
    )
    error_message: Optional[str] = Field(
        default=None, description="Why processing failed, when status is 'error'."
    )
    failure_reason: Optional[IngestFailure] = Field(
        default=None,
        description="Machine-readable cause of the failure, when status is 'error'.",
    )
    crawl_entire_site: Optional[bool] = Field(
        default=None,
        description="Whether the whole site was crawled rather than the single page at source_url.",
    )
    scraped_pages_count: Optional[int] = Field(
        default=None, description="How many pages were read for 'url' sources."
    )
    content_preview: Optional[str] = Field(
        default=None, description="A short plain-text preview of the content."
    )
    processing_started_at_unix: Optional[int] = Field(
        default=None,
        description="When processing started, as a Unix timestamp in seconds.",
    )
    id: str = Field(description="The knowledge source's ID.")
    created_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
    updated_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
