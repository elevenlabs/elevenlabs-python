from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .permitted_conversation_history_metadata_common_model import (
    PermittedConversationHistoryMetadataCommonModel,
)
from .conversation_history_analysis_common_model import (
    ConversationHistoryAnalysisCommonModel,
)
from .visited_agent_ref import VisitedAgentRef
from .permitted_conversation_initiation_client_data_request import (
    PermittedConversationInitiationClientDataRequest,
)
from .permitted_conversation_history_transcript_response_model import (
    PermittedConversationHistoryTranscriptResponseModel,
)
from .withheld import Withheld

PermittedGetConversationResponseModelStatus = typing.Union[
    typing.Literal["initiated", "in-progress", "processing", "done", "failed"],
    typing.Any,
]

# Union type for PermittedGetConversationResponseModelHasAudio
# Pydantic will attempt to validate against each type in order
PermittedGetConversationResponseModelHasAudio = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedGetConversationResponseModelHasAudio
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedGetConversationResponseModelHasAudio_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedGetConversationResponseModelHasAudio
)


# Union type for PermittedGetConversationResponseModelHasUserAudio
# Pydantic will attempt to validate against each type in order
PermittedGetConversationResponseModelHasUserAudio = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedGetConversationResponseModelHasUserAudio
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedGetConversationResponseModelHasUserAudio_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedGetConversationResponseModelHasUserAudio)
)


# Union type for PermittedGetConversationResponseModelHasResponseAudio
# Pydantic will attempt to validate against each type in order
PermittedGetConversationResponseModelHasResponseAudio = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedGetConversationResponseModelHasResponseAudio
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedGetConversationResponseModelHasResponseAudio_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedGetConversationResponseModelHasResponseAudio)
)


# Union type for PermittedGetConversationResponseModelHasAuxiliaryAudio
# Pydantic will attempt to validate against each type in order
PermittedGetConversationResponseModelHasAuxiliaryAudio = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedGetConversationResponseModelHasAuxiliaryAudio
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedGetConversationResponseModelHasAuxiliaryAudio_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedGetConversationResponseModelHasAuxiliaryAudio)
)


# Union type for PermittedGetConversationResponseModelOtlpTraces
# Pydantic will attempt to validate against each type in order
PermittedGetConversationResponseModelOtlpTraces = Union[Dict[str, Any], Withheld]
# TypeAdapter for runtime validation of PermittedGetConversationResponseModelOtlpTraces
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedGetConversationResponseModelOtlpTraces_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedGetConversationResponseModelOtlpTraces
)


class PermittedGetConversationResponseModel(BaseModel):
    """PermittedGetConversationResponseModel

    :param agent_id: agent_id
    :type agent_id: str
    :param agent_name: agent_name, defaults to None
    :type agent_name: str, optional
    :param conversation_product: conversation_product, defaults to None
    :type conversation_product: str, optional
    :param status: status
    :type status: PermittedGetConversationResponseModelStatus
    :param user_id: user_id, defaults to None
    :type user_id: str, optional
    :param branch_id: branch_id, defaults to None
    :type branch_id: str, optional
    :param version_id: The ID of the agent version used for this conversation, defaults to None
    :type version_id: str, optional
    :param metadata: metadata
    :type metadata: PermittedConversationHistoryMetadataCommonModel
    :param analysis: analysis, defaults to None
    :type analysis: ConversationHistoryAnalysisCommonModel, optional
    :param user_message_count: Number of user transcript turns with text; tool-only turns are not counted. `null` for older conversations before this field whose transcript was deleted., defaults to None
    :type user_message_count: int, optional
    :param agent_message_count: Number of agent transcript turns with text; tool-only turns are not counted. `null` for older conversations before this field whose transcript was deleted., defaults to None
    :type agent_message_count: int, optional
    :param visited_agents: visited_agents, defaults to None
    :type visited_agents: List[VisitedAgentRef], optional
    :param conversation_initiation_client_data: conversation_initiation_client_data, defaults to None
    :type conversation_initiation_client_data: PermittedConversationInitiationClientDataRequest, optional
    :param environment: environment, defaults to None
    :type environment: str, optional
    :param conversation_id: conversation_id
    :type conversation_id: str
    :param has_audio: has_audio
    :type has_audio: PermittedGetConversationResponseModelHasAudio
    :param has_user_audio: has_user_audio
    :type has_user_audio: PermittedGetConversationResponseModelHasUserAudio
    :param has_response_audio: has_response_audio
    :type has_response_audio: PermittedGetConversationResponseModelHasResponseAudio
    :param has_auxiliary_audio: has_auxiliary_audio
    :type has_auxiliary_audio: PermittedGetConversationResponseModelHasAuxiliaryAudio
    :param transcript: transcript
    :type transcript: List[PermittedConversationHistoryTranscriptResponseModel]
    :param tag_ids: Conversation tag ids assigned to this conversation., defaults to None
    :type tag_ids: List[str], optional
    :param otlp_traces: OpenTelemetry trace payload when the request uses format=opentelemetry; otherwise omitted., defaults to None
    :type otlp_traces: PermittedGetConversationResponseModelOtlpTraces, optional
    """

    agent_id: str
    agent_name: Optional[str] = Field(default=None)
    conversation_product: Optional[str] = Field(default=None)
    status: PermittedGetConversationResponseModelStatus
    user_id: Optional[str] = Field(default=None)
    branch_id: Optional[str] = Field(default=None)
    version_id: Optional[str] = Field(
        default=None,
        description="The ID of the agent version used for this conversation",
    )
    metadata: PermittedConversationHistoryMetadataCommonModel
    analysis: Optional[ConversationHistoryAnalysisCommonModel] = Field(default=None)
    user_message_count: Optional[int] = Field(
        default=None,
        description="Number of user transcript turns with text; tool-only turns are not counted. `null` for older conversations before this field whose transcript was deleted.",
    )
    agent_message_count: Optional[int] = Field(
        default=None,
        description="Number of agent transcript turns with text; tool-only turns are not counted. `null` for older conversations before this field whose transcript was deleted.",
    )
    visited_agents: Optional[List[VisitedAgentRef]] = Field(default=None)
    conversation_initiation_client_data: Optional[
        PermittedConversationInitiationClientDataRequest
    ] = Field(default=None)
    environment: Optional[str] = Field(default=None)
    conversation_id: str
    has_audio: PermittedGetConversationResponseModelHasAudio
    has_user_audio: PermittedGetConversationResponseModelHasUserAudio
    has_response_audio: PermittedGetConversationResponseModelHasResponseAudio
    has_auxiliary_audio: PermittedGetConversationResponseModelHasAuxiliaryAudio
    transcript: List[PermittedConversationHistoryTranscriptResponseModel]
    tag_ids: Optional[List[str]] = Field(
        default=None, description="Conversation tag ids assigned to this conversation."
    )
    otlp_traces: Optional[PermittedGetConversationResponseModelOtlpTraces] = Field(
        default=None,
        description="OpenTelemetry trace payload when the request uses format=opentelemetry; otherwise omitted.",
    )
