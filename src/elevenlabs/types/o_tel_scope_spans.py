from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .o_tel_scope import OTelScope
from .o_tel_span import OTelSpan


class OTelScopeSpans(BaseModel):
    """OTelScopeSpans

    :param scope: scope
    :type scope: OTelScope
    :param spans: spans
    :type spans: List[OTelSpan]
    """

    scope: OTelScope
    spans: List[OTelSpan]
