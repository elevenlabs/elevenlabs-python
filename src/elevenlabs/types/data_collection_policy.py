from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class DataCollectionPolicy(BaseModel):
    """DataCollectionPolicy

    :param callback_time: callback_time, defaults to None
    :type callback_time: str, optional
    :param redirect_phone_number: redirect_phone_number, defaults to None
    :type redirect_phone_number: str, optional
    :param stop: stop, defaults to None
    :type stop: str, optional
    :param mappings: Copies data collection results into dynamic variables for later calls: each key is a data collection item ID and its value the variable's name., defaults to None
    :type mappings: Dict[str, str], optional
    """

    callback_time: Optional[str] = Field(default=None)
    redirect_phone_number: Optional[str] = Field(default=None)
    stop: Optional[str] = Field(default=None)
    mappings: Optional[Dict[str, str]] = Field(
        default=None,
        description="Copies data collection results into dynamic variables for later calls: each key is a data collection item ID and its value the variable's name.",
    )
