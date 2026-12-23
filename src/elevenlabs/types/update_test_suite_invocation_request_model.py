from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class UpdateTestSuiteInvocationRequestModel(BaseModel):
    """UpdateTestSuiteInvocationRequestModel

    :param name: New name for the test invocation. Set to null to restore the generated title.
    :type name: str
    """

    name: Optional[str] = Field(
        description="New name for the test invocation. Set to null to restore the generated title."
    )
