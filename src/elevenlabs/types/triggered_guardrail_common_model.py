from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .guardrail_type import GuardrailType
from .triggered_guardrail_procedure_model import TriggeredGuardrailProcedureModel
from .guardrail_execution_mode import GuardrailExecutionMode
from .guardrail_llm_verdict import GuardrailLlmVerdict
from .guardrail_classifier_verdict import GuardrailClassifierVerdict
from .guardrail_unknown_verdict import GuardrailUnknownVerdict


# fernMode variant type for a shared-component member of TriggeredGuardrailCommonModelGuardrailDetails
class TriggeredGuardrailCommonModelGuardrailDetails_Llm(GuardrailLlmVerdict):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of TriggeredGuardrailCommonModelGuardrailDetails
class TriggeredGuardrailCommonModelGuardrailDetails_Classifier(
    GuardrailClassifierVerdict
):
    type: Literal["classifier"] = Field(default="classifier")


# fernMode variant type for a shared-component member of TriggeredGuardrailCommonModelGuardrailDetails
class TriggeredGuardrailCommonModelGuardrailDetails_Unknown(GuardrailUnknownVerdict):
    type: Literal["unknown"] = Field(default="unknown")


# Union type for TriggeredGuardrailCommonModelGuardrailDetails
# Pydantic selects the member by the value of its "type" field
TriggeredGuardrailCommonModelGuardrailDetails = Annotated[
    Union[
        TriggeredGuardrailCommonModelGuardrailDetails_Llm,
        TriggeredGuardrailCommonModelGuardrailDetails_Classifier,
        TriggeredGuardrailCommonModelGuardrailDetails_Unknown,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TriggeredGuardrailCommonModelGuardrailDetails
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TriggeredGuardrailCommonModelGuardrailDetails_adapter: TypeAdapter[Any] = TypeAdapter(
    TriggeredGuardrailCommonModelGuardrailDetails
)


class TriggeredGuardrailCommonModel(BaseModel):
    """TriggeredGuardrailCommonModel

    :param guardrail_type: guardrail_type
    :type guardrail_type: GuardrailType
    :param guardrail_name: guardrail_name, defaults to None
    :type guardrail_name: str, optional
    :param procedure: Set when the guardrail is defined on a procedure rather than in the agent's guardrail settings., defaults to None
    :type procedure: TriggeredGuardrailProcedureModel, optional
    :param execution_mode: `blocking` if the agent's response waited for the guardrail, `streaming` if the guardrail ran while the response was sent., defaults to None
    :type execution_mode: GuardrailExecutionMode, optional
    :param guardrail_details: Why the guardrail triggered: the LLM's rationale for custom guardrails, or the score and threshold for moderation and content guardrails., defaults to None
    :type guardrail_details: TriggeredGuardrailCommonModelGuardrailDetails, optional
    """

    guardrail_type: GuardrailType
    guardrail_name: Optional[str] = Field(default=None)
    procedure: Optional[TriggeredGuardrailProcedureModel] = Field(
        default=None,
        description="Set when the guardrail is defined on a procedure rather than in the agent's guardrail settings.",
    )
    execution_mode: Optional[GuardrailExecutionMode] = Field(
        default=None,
        description="`blocking` if the agent's response waited for the guardrail, `streaming` if the guardrail ran while the response was sent.",
    )
    guardrail_details: Optional[TriggeredGuardrailCommonModelGuardrailDetails] = Field(
        default=None,
        description="Why the guardrail triggered: the LLM's rationale for custom guardrails, or the score and threshold for moderation and content guardrails.",
    )
