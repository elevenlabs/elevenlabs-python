from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel

# Union type for OTelAttributeValueValue
# Pydantic will attempt to validate against each type in order
OTelAttributeValueValue = Union[str, bool, float]
# TypeAdapter for runtime validation of OTelAttributeValueValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OTelAttributeValueValue_adapter: TypeAdapter[Any] = TypeAdapter(OTelAttributeValueValue)


class OTelAttribute(BaseModel):
    """OTelAttribute

    :param key: key
    :type key: str
    :param value: value
    :type value: Dict[str, OTelAttributeValueValue]
    """

    key: str
    value: Dict[str, OTelAttributeValueValue]
