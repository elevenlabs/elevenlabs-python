from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .o_tel_resource import OTelResource
from .o_tel_scope_spans import OTelScopeSpans


class OTelResourceSpans(BaseModel):
    """OTelResourceSpans

    :param resource: resource
    :type resource: OTelResource
    :param scope_spans: scope_spans
    :type scope_spans: List[OTelScopeSpans]
    """

    resource: OTelResource
    scope_spans: List[OTelScopeSpans] = Field(
        validation_alias="scopeSpans", serialization_alias="scopeSpans"
    )
