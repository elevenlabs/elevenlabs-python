from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .attached_test_model import AttachedTestModel
from .withheld import Withheld

# Union type for PermittedAgentTestingSettingsAttachedTests
# Pydantic will attempt to validate against each type in order
PermittedAgentTestingSettingsAttachedTests = Union[List[AttachedTestModel], Withheld]
# TypeAdapter for runtime validation of PermittedAgentTestingSettingsAttachedTests
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentTestingSettingsAttachedTests_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentTestingSettingsAttachedTests
)


class PermittedAgentTestingSettings(BaseModel):
    """PermittedAgentTestingSettings

    :param attached_tests: List of test IDs that should be run for this agent, defaults to None
    :type attached_tests: PermittedAgentTestingSettingsAttachedTests, optional
    """

    attached_tests: Optional[PermittedAgentTestingSettingsAttachedTests] = Field(
        default=None, description="List of test IDs that should be run for this agent"
    )
