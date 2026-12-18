from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class DataCollectionConfig(BaseModel):
    """The agent's data collection items that steer follow-up calls. Each defaults to the built-in item for its purpose; `null` turns it off.

    :param callback_time: The item holding when the contact asked to be called back., defaults to None
    :type callback_time: str, optional
    :param redirect_phone_number: The item holding another number the contact asked to be called on., defaults to None
    :type redirect_phone_number: str, optional
    :param stop: The item that is true when the contact asked not to be called again., defaults to None
    :type stop: str, optional
    :param mappings: Copies data collection results into dynamic variables for later calls: each key is a data collection item ID and its value the variable's name., defaults to None
    :type mappings: Dict[str, str], optional
    """

    callback_time: Optional[str] = Field(
        default=None,
        description="The item holding when the contact asked to be called back.",
    )
    redirect_phone_number: Optional[str] = Field(
        default=None,
        description="The item holding another number the contact asked to be called on.",
    )
    stop: Optional[str] = Field(
        default=None,
        description="The item that is true when the contact asked not to be called again.",
    )
    mappings: Optional[Dict[str, str]] = Field(
        default=None,
        description="Copies data collection results into dynamic variables for later calls: each key is a data collection item ID and its value the variable's name.",
    )
