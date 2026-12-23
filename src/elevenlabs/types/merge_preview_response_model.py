from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from typing import Literal
from .utils.base_model import BaseModel
from .conversational_config import ConversationalConfig
from .agent_metadata_response_model import AgentMetadataResponseModel
from .agent_platform_settings_response_model import AgentPlatformSettingsResponseModel
from .get_whats_app_account_response import GetWhatsAppAccountResponse
from .agent_workflow_response_model import AgentWorkflowResponseModel
from .resource_access_info import ResourceAccessInfo
from .procedure_ref_response_model import ProcedureRefResponseModel
from .field_conflict import FieldConflict
from .get_phone_number_twilio_response_model import GetPhoneNumberTwilioResponseModel
from .get_phone_number_exotel_response_model import GetPhoneNumberExotelResponseModel
from .get_phone_number_sip_trunk_response_model import (
    GetPhoneNumberSipTrunkResponseModel,
)


# fernMode variant type for a shared-component member of MergePreviewResponseModelPhoneNumbersItem
class MergePreviewResponseModelPhoneNumbersItem_Twilio(
    GetPhoneNumberTwilioResponseModel
):
    provider: Literal["twilio"] = Field(default="twilio", description="Phone provider")


# fernMode variant type for a shared-component member of MergePreviewResponseModelPhoneNumbersItem
class MergePreviewResponseModelPhoneNumbersItem_Exotel(
    GetPhoneNumberExotelResponseModel
):
    provider: Literal["exotel"] = Field(default="exotel", description="Phone provider")


# fernMode variant type for a shared-component member of MergePreviewResponseModelPhoneNumbersItem
class MergePreviewResponseModelPhoneNumbersItem_SipTrunk(
    GetPhoneNumberSipTrunkResponseModel
):
    provider: Literal["sip_trunk"] = Field(
        default="sip_trunk", description="Phone provider"
    )


# Union type for MergePreviewResponseModelPhoneNumbersItem
# Pydantic selects the member by the value of its "provider" field
MergePreviewResponseModelPhoneNumbersItem = Annotated[
    Union[
        MergePreviewResponseModelPhoneNumbersItem_Twilio,
        MergePreviewResponseModelPhoneNumbersItem_Exotel,
        MergePreviewResponseModelPhoneNumbersItem_SipTrunk,
    ],
    Field(discriminator="provider"),
]
# TypeAdapter for runtime validation of MergePreviewResponseModelPhoneNumbersItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

MergePreviewResponseModelPhoneNumbersItem_adapter: TypeAdapter[Any] = TypeAdapter(
    MergePreviewResponseModelPhoneNumbersItem
)


class MergePreviewResponseModel(BaseModel):
    """MergePreviewResponseModel

    :param agent_id: The ID of the agent
    :type agent_id: str
    :param name: The name of the agent
    :type name: str
    :param conversation_config: conversation_config
    :type conversation_config: ConversationalConfig
    :param metadata: metadata
    :type metadata: AgentMetadataResponseModel
    :param platform_settings: platform_settings, defaults to None
    :type platform_settings: AgentPlatformSettingsResponseModel, optional
    :param phone_numbers: The phone numbers of the agent, defaults to None
    :type phone_numbers: List[MergePreviewResponseModelPhoneNumbersItem], optional
    :param whatsapp_accounts: WhatsApp accounts assigned to the agent, defaults to None
    :type whatsapp_accounts: List[GetWhatsAppAccountResponse], optional
    :param workflow: workflow, defaults to None
    :type workflow: AgentWorkflowResponseModel, optional
    :param access_info: The access information of the agent for the user, defaults to None
    :type access_info: ResourceAccessInfo, optional
    :param tags: Agent tags used to categorize the agent, defaults to None
    :type tags: List[str], optional
    :param version_id: The ID of the version the agent is on, defaults to None
    :type version_id: str, optional
    :param branch_id: The ID of the branch the agent is on, defaults to None
    :type branch_id: str, optional
    :param main_branch_id: The ID of the main branch for this agent, defaults to None
    :type main_branch_id: str, optional
    :param procedures: Procedures keyed by procedure_id., defaults to None
    :type procedures: Dict[str, ProcedureRefResponseModel], optional
    :param default_hold_audio_url: URL of the default hold tone played to queued callers when no custom hold audio is uploaded, so the dashboard can preview it., defaults to None
    :type default_hold_audio_url: str, optional
    :param overridden_fields: Dot-paths of config fields where both branches modified the same field relative to their common ancestor (conflicts). Present regardless of which side wins the conflict., defaults to None
    :type overridden_fields: List[str], optional
    :param conflicts: Structured view of the same conflicts as overridden_fields, each carrying the value on the base (common ancestor), source branch, and target branch so the divergence can be presented and resolved field-by-field. A merge or rebase is rejected while any of them has no resolution in `conflict_resolutions`, unless the merge is forced., defaults to None
    :type conflicts: List[FieldConflict], optional
    :param source_identical_to_target: True when the merge/rebase would be a no-op, i.e. the merged result is identical to the source branch tip. The rebase endpoint rejects in this case., defaults to None
    :type source_identical_to_target: bool, optional
    :param source_tip_version_id: Tip version of the source branch (the rebased branch for a rebase) the preview was computed from., defaults to None
    :type source_tip_version_id: str, optional
    :param target_tip_version_id: Tip version of the target branch (main for a rebase) the preview was computed from., defaults to None
    :type target_tip_version_id: str, optional
    :param merge_error: Why the merge doesn't combine into a valid configuration while conflicts are left to resolve. The preview then shows the branch the merge writes unchanged., defaults to None
    :type merge_error: str, optional
    """

    agent_id: str = Field(description="The ID of the agent")
    name: str = Field(description="The name of the agent")
    conversation_config: ConversationalConfig
    metadata: AgentMetadataResponseModel
    platform_settings: Optional[AgentPlatformSettingsResponseModel] = Field(
        default=None
    )
    phone_numbers: Optional[List[MergePreviewResponseModelPhoneNumbersItem]] = Field(
        default=None, description="The phone numbers of the agent"
    )
    whatsapp_accounts: Optional[List[GetWhatsAppAccountResponse]] = Field(
        default=None, description="WhatsApp accounts assigned to the agent"
    )
    workflow: Optional[AgentWorkflowResponseModel] = Field(default=None)
    access_info: Optional[ResourceAccessInfo] = Field(
        default=None, description="The access information of the agent for the user"
    )
    tags: Optional[List[str]] = Field(
        default=None, description="Agent tags used to categorize the agent"
    )
    version_id: Optional[str] = Field(
        default=None, description="The ID of the version the agent is on"
    )
    branch_id: Optional[str] = Field(
        default=None, description="The ID of the branch the agent is on"
    )
    main_branch_id: Optional[str] = Field(
        default=None, description="The ID of the main branch for this agent"
    )
    procedures: Optional[Dict[str, ProcedureRefResponseModel]] = Field(
        default=None, description="Procedures keyed by procedure_id."
    )
    default_hold_audio_url: Optional[str] = Field(
        default=None,
        description="URL of the default hold tone played to queued callers when no custom hold audio is uploaded, so the dashboard can preview it.",
    )
    overridden_fields: Optional[List[str]] = Field(
        default=None,
        description="Dot-paths of config fields where both branches modified the same field relative to their common ancestor (conflicts). Present regardless of which side wins the conflict.",
    )
    conflicts: Optional[List[FieldConflict]] = Field(
        default=None,
        description="Structured view of the same conflicts as overridden_fields, each carrying the value on the base (common ancestor), source branch, and target branch so the divergence can be presented and resolved field-by-field. A merge or rebase is rejected while any of them has no resolution in `conflict_resolutions`, unless the merge is forced.",
    )
    source_identical_to_target: Optional[bool] = Field(
        default=None,
        description="True when the merge/rebase would be a no-op, i.e. the merged result is identical to the source branch tip. The rebase endpoint rejects in this case.",
    )
    source_tip_version_id: Optional[str] = Field(
        default=None,
        description="Tip version of the source branch (the rebased branch for a rebase) the preview was computed from.",
    )
    target_tip_version_id: Optional[str] = Field(
        default=None,
        description="Tip version of the target branch (main for a rebase) the preview was computed from.",
    )
    merge_error: Optional[str] = Field(
        default=None,
        description="Why the merge doesn't combine into a valid configuration while conflicts are left to resolve. The preview then shows the branch the merge writes unchanged.",
    )
