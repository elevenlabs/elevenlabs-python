from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .get_response_unit_test_response_model import GetResponseUnitTestResponseModel
from .get_tool_call_unit_test_response_model import GetToolCallUnitTestResponseModel
from .get_simulation_test_response_model import GetSimulationTestResponseModel


# fernMode variant type for a shared-component member of GetTestsResponse
class GetTestsResponse_Llm(GetResponseUnitTestResponseModel):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of GetTestsResponse
class GetTestsResponse_Tool(GetToolCallUnitTestResponseModel):
    type: Literal["tool"] = Field(default="tool")


# fernMode variant type for a shared-component member of GetTestsResponse
class GetTestsResponse_Simulation(GetSimulationTestResponseModel):
    type: Literal["simulation"] = Field(default="simulation")


# Union type for GetTestsResponse
# Pydantic selects the member by the value of its "type" field
GetTestsResponse = Annotated[
    Union[GetTestsResponse_Llm, GetTestsResponse_Tool, GetTestsResponse_Simulation],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of GetTestsResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetTestsResponse_adapter: TypeAdapter[Any] = TypeAdapter(GetTestsResponse)
