from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .guardrail_execution_mode import GuardrailExecutionMode
from .content_config import ContentConfig
from .end_call_trigger_action import EndCallTriggerAction
from .retry_trigger_action import RetryTriggerAction


# fernMode variant type for a shared-component member of ContentGuardrailOutputTriggerAction
class ContentGuardrailOutputTriggerAction_EndCall(EndCallTriggerAction):
    type: Literal["end_call"] = Field(default="end_call")


# fernMode variant type for a shared-component member of ContentGuardrailOutputTriggerAction
class ContentGuardrailOutputTriggerAction_Retry(RetryTriggerAction):
    type: Literal["retry"] = Field(default="retry")


# Union type for ContentGuardrailOutputTriggerAction
# Pydantic selects the member by the value of its "type" field
ContentGuardrailOutputTriggerAction = Annotated[
    Union[
        ContentGuardrailOutputTriggerAction_EndCall,
        ContentGuardrailOutputTriggerAction_Retry,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ContentGuardrailOutputTriggerAction
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ContentGuardrailOutputTriggerAction_adapter: TypeAdapter[Any] = TypeAdapter(
    ContentGuardrailOutputTriggerAction
)


class ContentGuardrailOutput(BaseModel):
    """ContentGuardrailOutput

    :param execution_mode: execution_mode, defaults to None
    :type execution_mode: GuardrailExecutionMode, optional
    :param config: config, defaults to None
    :type config: ContentConfig, optional
    :param trigger_action: trigger_action, defaults to None
    :type trigger_action: ContentGuardrailOutputTriggerAction, optional
    """

    execution_mode: Optional[GuardrailExecutionMode] = Field(default=None)
    config: Optional[ContentConfig] = Field(default=None)
    trigger_action: Optional[ContentGuardrailOutputTriggerAction] = Field(default=None)
