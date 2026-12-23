from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .tool_response_mock_config_input import ToolResponseMockConfigInput
from .webhook_tool_config_input import WebhookToolConfigInput
from .client_tool_config_input import ClientToolConfigInput
from .system_tool_config_input import SystemToolConfigInput


# fernMode variant type for a shared-component member of ToolRequestModelToolConfig
class ToolRequestModelToolConfig_Webhook(WebhookToolConfigInput):
    type: Literal["webhook"] = Field(default="webhook", description="The type of tool")


# fernMode variant type for a shared-component member of ToolRequestModelToolConfig
class ToolRequestModelToolConfig_Client(ClientToolConfigInput):
    type: Literal["client"] = Field(default="client", description="The type of tool")


# fernMode variant type for a shared-component member of ToolRequestModelToolConfig
class ToolRequestModelToolConfig_System(SystemToolConfigInput):
    type: Literal["system"] = Field(default="system", description="The type of tool")


# Union type for ToolRequestModelToolConfig
# Pydantic selects the member by the value of its "type" field
ToolRequestModelToolConfig = Annotated[
    Union[
        ToolRequestModelToolConfig_Webhook,
        ToolRequestModelToolConfig_Client,
        ToolRequestModelToolConfig_System,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ToolRequestModelToolConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ToolRequestModelToolConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    ToolRequestModelToolConfig
)


class ToolRequestModel(BaseModel):
    """ToolRequestModel

    :param tool_config: Configuration for the tool
    :type tool_config: ToolRequestModelToolConfig
    :param response_mocks: Mock responses with optional parameter conditions. Evaluated top-to-bottom; first match wins., defaults to None
    :type response_mocks: List[ToolResponseMockConfigInput], optional
    """

    tool_config: ToolRequestModelToolConfig = Field(
        description="Configuration for the tool"
    )
    response_mocks: Optional[List[ToolResponseMockConfigInput]] = Field(
        default=None,
        description="Mock responses with optional parameter conditions. Evaluated top-to-bottom; first match wins.",
    )
