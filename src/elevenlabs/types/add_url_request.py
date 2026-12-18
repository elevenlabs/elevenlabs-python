from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AddUrlRequest(BaseModel):
    """A web page or site to learn from.

    :param url: The HTTPS page or site to read.
    :type url: str
    :param crawl_entire_site: Crawl the whole site instead of only the page at url., defaults to None
    :type crawl_entire_site: bool, optional
    """

    url: str = Field(description="The HTTPS page or site to read.")
    crawl_entire_site: Optional[bool] = Field(
        default=None,
        description="Crawl the whole site instead of only the page at url.",
    )
