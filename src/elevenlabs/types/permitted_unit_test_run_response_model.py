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
from .test_run_status import TestRunStatus
from .permitted_conversation_history_transcript_common_model import (
    PermittedConversationHistoryTranscriptCommonModel,
)
from .triggered_guardrail_common_model import TriggeredGuardrailCommonModel
from .test_condition_result_common_model import TestConditionResultCommonModel
from .test_run_metadata import TestRunMetadata
from .permitted_response_unit_test_model import PermittedResponseUnitTestModel
from .permitted_tool_call_unit_test_model import PermittedToolCallUnitTestModel
from .permitted_simulation_test_model import PermittedSimulationTestModel
from .withheld import Withheld
from .conversation_charging_common_model import ConversationChargingCommonModel


# fernMode variant type for a shared-component member of PermittedUnitTestRunResponseModelTestInfo
class PermittedUnitTestRunResponseModelTestInfo_Llm(PermittedResponseUnitTestModel):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of PermittedUnitTestRunResponseModelTestInfo
class PermittedUnitTestRunResponseModelTestInfo_Tool(PermittedToolCallUnitTestModel):
    type: Literal["tool"] = Field(default="tool")


# fernMode variant type for a shared-component member of PermittedUnitTestRunResponseModelTestInfo
class PermittedUnitTestRunResponseModelTestInfo_Simulation(
    PermittedSimulationTestModel
):
    type: Literal["simulation"] = Field(default="simulation")


# Union type for PermittedUnitTestRunResponseModelTestInfo
# Pydantic selects the member by the value of its "type" field
PermittedUnitTestRunResponseModelTestInfo = Annotated[
    Union[
        PermittedUnitTestRunResponseModelTestInfo_Llm,
        PermittedUnitTestRunResponseModelTestInfo_Tool,
        PermittedUnitTestRunResponseModelTestInfo_Simulation,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PermittedUnitTestRunResponseModelTestInfo
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedUnitTestRunResponseModelTestInfo_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedUnitTestRunResponseModelTestInfo
)


# Union type for PermittedUnitTestRunResponseModelCreditsUsed
# Pydantic will attempt to validate against each type in order
PermittedUnitTestRunResponseModelCreditsUsed = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedUnitTestRunResponseModelCreditsUsed
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedUnitTestRunResponseModelCreditsUsed_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedUnitTestRunResponseModelCreditsUsed
)


# Union type for PermittedUnitTestRunResponseModelCharging
# Pydantic will attempt to validate against each type in order
PermittedUnitTestRunResponseModelCharging = Union[
    ConversationChargingCommonModel, Withheld
]
# TypeAdapter for runtime validation of PermittedUnitTestRunResponseModelCharging
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedUnitTestRunResponseModelCharging_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedUnitTestRunResponseModelCharging
)


class PermittedUnitTestRunResponseModel(BaseModel):
    """PermittedUnitTestRunResponseModel

    :param test_run_id: test_run_id
    :type test_run_id: str
    :param test_info: test_info, defaults to None
    :type test_info: PermittedUnitTestRunResponseModelTestInfo, optional
    :param test_invocation_id: test_invocation_id
    :type test_invocation_id: str
    :param agent_id: agent_id
    :type agent_id: str
    :param branch_id: branch_id, defaults to None
    :type branch_id: str, optional
    :param version_id: version_id, defaults to None
    :type version_id: str, optional
    :param ran_against_draft: ran_against_draft, defaults to None
    :type ran_against_draft: bool, optional
    :param workflow_node_id: workflow_node_id, defaults to None
    :type workflow_node_id: str, optional
    :param status: status
    :type status: TestRunStatus
    :param agent_responses: agent_responses, defaults to None
    :type agent_responses: List[PermittedConversationHistoryTranscriptCommonModel], optional
    :param triggered_guardrails: Guardrails observed during this run, including blocks before an agent response., defaults to None
    :type triggered_guardrails: List[TriggeredGuardrailCommonModel], optional
    :param test_id: test_id
    :type test_id: str
    :param test_name: test_name, defaults to None
    :type test_name: str, optional
    :param condition_result: condition_result, defaults to None
    :type condition_result: TestConditionResultCommonModel, optional
    :param last_updated_at_unix: last_updated_at_unix, defaults to None
    :type last_updated_at_unix: int, optional
    :param metadata: metadata, defaults to None
    :type metadata: TestRunMetadata, optional
    :param root_folder_id: root_folder_id, defaults to None
    :type root_folder_id: str, optional
    :param root_folder_name: root_folder_name, defaults to None
    :type root_folder_name: str, optional
    :param environment: environment, defaults to None
    :type environment: str, optional
    :param credits_used: Credits billed for this test run. None for runs created before cost tracking., defaults to None
    :type credits_used: PermittedUnitTestRunResponseModelCreditsUsed, optional
    :param charging: Finalized billing and provider-usage breakdown for this test run., defaults to None
    :type charging: PermittedUnitTestRunResponseModelCharging, optional
    """

    test_run_id: str
    test_info: Optional[PermittedUnitTestRunResponseModelTestInfo] = Field(default=None)
    test_invocation_id: str
    agent_id: str
    branch_id: Optional[str] = Field(default=None)
    version_id: Optional[str] = Field(default=None)
    ran_against_draft: Optional[bool] = Field(default=None)
    workflow_node_id: Optional[str] = Field(default=None)
    status: TestRunStatus
    agent_responses: Optional[
        List[PermittedConversationHistoryTranscriptCommonModel]
    ] = Field(default=None)
    triggered_guardrails: Optional[List[TriggeredGuardrailCommonModel]] = Field(
        default=None,
        description="Guardrails observed during this run, including blocks before an agent response.",
    )
    test_id: str
    test_name: Optional[str] = Field(default=None)
    condition_result: Optional[TestConditionResultCommonModel] = Field(default=None)
    last_updated_at_unix: Optional[int] = Field(default=None)
    metadata: Optional[TestRunMetadata] = Field(default=None)
    root_folder_id: Optional[str] = Field(default=None)
    root_folder_name: Optional[str] = Field(default=None)
    environment: Optional[str] = Field(default=None)
    credits_used: Optional[PermittedUnitTestRunResponseModelCreditsUsed] = Field(
        default=None,
        description="Credits billed for this test run. None for runs created before cost tracking.",
    )
    charging: Optional[PermittedUnitTestRunResponseModelCharging] = Field(
        default=None,
        description="Finalized billing and provider-usage breakdown for this test run.",
    )
