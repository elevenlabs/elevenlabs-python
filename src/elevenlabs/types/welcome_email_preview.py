from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class WelcomeEmailPreview(BaseModel):
    """What the dashboard preview needs besides the copy, worked out as the send would.

    :param brand_values: brand_values
    :type brand_values: Dict[str, str]
    :param from_line: from_line
    :type from_line: str
    :param product_name: product_name
    :type product_name: str
    :param logo_url: logo_url
    :type logo_url: str
    :param brand_color: brand_color
    :type brand_color: str
    :param button_text_color: button_text_color
    :type button_text_color: str
    """

    brand_values: Dict[str, str]
    from_line: str
    product_name: str
    logo_url: Optional[str]
    brand_color: str
    button_text_color: str
