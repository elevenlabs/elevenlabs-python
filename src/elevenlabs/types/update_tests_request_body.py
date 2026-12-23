from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .update_response_unit_test_request import UpdateResponseUnitTestRequest
from .update_tool_call_unit_test_request import UpdateToolCallUnitTestRequest
from .update_simulation_test_request import UpdateSimulationTestRequest


# fernMode variant type for a shared-component member of UpdateTestsRequestBody
class UpdateTestsRequestBody_Llm(UpdateResponseUnitTestRequest):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of UpdateTestsRequestBody
class UpdateTestsRequestBody_Tool(UpdateToolCallUnitTestRequest):
    type: Literal["tool"] = Field(default="tool")


# fernMode variant type for a shared-component member of UpdateTestsRequestBody
class UpdateTestsRequestBody_Simulation(UpdateSimulationTestRequest):
    type: Literal["simulation"] = Field(default="simulation")


# Union type for UpdateTestsRequestBody
# Pydantic selects the member by the value of its "type" field
UpdateTestsRequestBody = Annotated[
    Union[
        UpdateTestsRequestBody_Llm,
        UpdateTestsRequestBody_Tool,
        UpdateTestsRequestBody_Simulation,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of UpdateTestsRequestBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdateTestsRequestBody_adapter: TypeAdapter[Any] = TypeAdapter(UpdateTestsRequestBody)
