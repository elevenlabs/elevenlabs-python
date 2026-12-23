from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .create_response_unit_test_request import CreateResponseUnitTestRequest
from .create_tool_call_unit_test_request import CreateToolCallUnitTestRequest
from .create_simulation_test_request import CreateSimulationTestRequest


# fernMode variant type for a shared-component member of CreateTestsRequestBody
class CreateTestsRequestBody_Llm(CreateResponseUnitTestRequest):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of CreateTestsRequestBody
class CreateTestsRequestBody_Tool(CreateToolCallUnitTestRequest):
    type: Literal["tool"] = Field(default="tool")


# fernMode variant type for a shared-component member of CreateTestsRequestBody
class CreateTestsRequestBody_Simulation(CreateSimulationTestRequest):
    type: Literal["simulation"] = Field(default="simulation")


# Union type for CreateTestsRequestBody
# Pydantic selects the member by the value of its "type" field
CreateTestsRequestBody = Annotated[
    Union[
        CreateTestsRequestBody_Llm,
        CreateTestsRequestBody_Tool,
        CreateTestsRequestBody_Simulation,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CreateTestsRequestBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateTestsRequestBody_adapter: TypeAdapter[Any] = TypeAdapter(CreateTestsRequestBody)
