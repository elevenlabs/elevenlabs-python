from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .o_tel_attribute import OTelAttribute


class OTelResource(BaseModel):
    """OTelResource

    :param attributes: attributes
    :type attributes: List[OTelAttribute]
    """

    attributes: List[OTelAttribute]
