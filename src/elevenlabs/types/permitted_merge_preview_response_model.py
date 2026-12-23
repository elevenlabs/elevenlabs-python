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
from .permitted_conversational_config_api_model import (
    PermittedConversationalConfigApiModel,
)
from .permitted_agent_metadata_response_model import PermittedAgentMetadataResponseModel
from .permitted_agent_platform_settings_response_model import (
    PermittedAgentPlatformSettingsResponseModel,
)
from .permitted_resource_access_info import PermittedResourceAccessInfo
from .permitted_field_conflict import PermittedFieldConflict
from .withheld import Withheld
from .get_phone_number_twilio_response_model import GetPhoneNumberTwilioResponseModel
from .get_phone_number_exotel_response_model import GetPhoneNumberExotelResponseModel
from .get_phone_number_sip_trunk_response_model import (
    GetPhoneNumberSipTrunkResponseModel,
)
from .get_whats_app_account_response import GetWhatsAppAccountResponse
from .permitted_agent_workflow_response_model import PermittedAgentWorkflowResponseModel
from .procedure_ref_response_model import ProcedureRefResponseModel


# fernMode variant type for a shared-component member of PhoneNumbers12
class PhoneNumbers12_Twilio(GetPhoneNumberTwilioResponseModel):
    provider: Literal["twilio"] = Field(default="twilio", description="Phone provider")


# fernMode variant type for a shared-component member of PhoneNumbers12
class PhoneNumbers12_Exotel(GetPhoneNumberExotelResponseModel):
    provider: Literal["exotel"] = Field(default="exotel", description="Phone provider")


# fernMode variant type for a shared-component member of PhoneNumbers12
class PhoneNumbers12_SipTrunk(GetPhoneNumberSipTrunkResponseModel):
    provider: Literal["sip_trunk"] = Field(
        default="sip_trunk", description="Phone provider"
    )


# Union type for PhoneNumbers12
# Pydantic selects the member by the value of its "provider" field
PhoneNumbers12 = Annotated[
    Union[PhoneNumbers12_Twilio, PhoneNumbers12_Exotel, PhoneNumbers12_SipTrunk],
    Field(discriminator="provider"),
]
# TypeAdapter for runtime validation of PhoneNumbers12
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PhoneNumbers12_adapter: TypeAdapter[Any] = TypeAdapter(PhoneNumbers12)


# Union type for PermittedMergePreviewResponseModelPhoneNumbers
# Pydantic will attempt to validate against each type in order
PermittedMergePreviewResponseModelPhoneNumbers = Union[List[PhoneNumbers12], Withheld]
# TypeAdapter for runtime validation of PermittedMergePreviewResponseModelPhoneNumbers
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedMergePreviewResponseModelPhoneNumbers_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedMergePreviewResponseModelPhoneNumbers
)


# Union type for PermittedMergePreviewResponseModelWhatsappAccounts
# Pydantic will attempt to validate against each type in order
PermittedMergePreviewResponseModelWhatsappAccounts = Union[
    List[GetWhatsAppAccountResponse], Withheld
]
# TypeAdapter for runtime validation of PermittedMergePreviewResponseModelWhatsappAccounts
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedMergePreviewResponseModelWhatsappAccounts_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedMergePreviewResponseModelWhatsappAccounts)
)


# Union type for PermittedMergePreviewResponseModelWorkflow
# Pydantic will attempt to validate against each type in order
PermittedMergePreviewResponseModelWorkflow = Union[
    PermittedAgentWorkflowResponseModel, Withheld
]
# TypeAdapter for runtime validation of PermittedMergePreviewResponseModelWorkflow
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedMergePreviewResponseModelWorkflow_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedMergePreviewResponseModelWorkflow
)


# Union type for PermittedMergePreviewResponseModelProcedures
# Pydantic will attempt to validate against each type in order
PermittedMergePreviewResponseModelProcedures = Union[
    Dict[str, ProcedureRefResponseModel], Withheld
]
# TypeAdapter for runtime validation of PermittedMergePreviewResponseModelProcedures
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedMergePreviewResponseModelProcedures_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedMergePreviewResponseModelProcedures
)


# Union type for PermittedMergePreviewResponseModelMergeError
# Pydantic will attempt to validate against each type in order
PermittedMergePreviewResponseModelMergeError = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedMergePreviewResponseModelMergeError
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedMergePreviewResponseModelMergeError_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedMergePreviewResponseModelMergeError
)


class PermittedMergePreviewResponseModel(BaseModel):
    """PermittedMergePreviewResponseModel

    :param agent_id: The ID of the agent
    :type agent_id: str
    :param name: The name of the agent
    :type name: str
    :param conversation_config: conversation_config
    :type conversation_config: PermittedConversationalConfigApiModel
    :param metadata: metadata
    :type metadata: PermittedAgentMetadataResponseModel
    :param platform_settings: platform_settings, defaults to None
    :type platform_settings: PermittedAgentPlatformSettingsResponseModel, optional
    :param phone_numbers: The phone numbers of the agent, defaults to None
    :type phone_numbers: PermittedMergePreviewResponseModelPhoneNumbers, optional
    :param whatsapp_accounts: WhatsApp accounts assigned to the agent, defaults to None
    :type whatsapp_accounts: PermittedMergePreviewResponseModelWhatsappAccounts, optional
    :param workflow: The workflow of the agent, defaults to None
    :type workflow: PermittedMergePreviewResponseModelWorkflow, optional
    :param access_info: The access information of the agent for the user, defaults to None
    :type access_info: PermittedResourceAccessInfo, optional
    :param tags: Agent tags used to categorize the agent, defaults to None
    :type tags: List[str], optional
    :param version_id: The ID of the version the agent is on, defaults to None
    :type version_id: str, optional
    :param branch_id: The ID of the branch the agent is on, defaults to None
    :type branch_id: str, optional
    :param main_branch_id: The ID of the main branch for this agent, defaults to None
    :type main_branch_id: str, optional
    :param procedures: Procedures keyed by procedure_id., defaults to None
    :type procedures: PermittedMergePreviewResponseModelProcedures, optional
    :param default_hold_audio_url: URL of the default hold tone played to queued callers when no custom hold audio is uploaded, so the dashboard can preview it., defaults to None
    :type default_hold_audio_url: str, optional
    :param overridden_fields: Dot-paths of config fields where both branches modified the same field relative to their common ancestor (conflicts). Present regardless of which side wins the conflict., defaults to None
    :type overridden_fields: List[str], optional
    :param conflicts: Structured view of the same conflicts as overridden_fields, each carrying the value on the base (common ancestor), source branch, and target branch so the divergence can be presented and resolved field-by-field. A merge or rebase is rejected while any of them has no resolution in `conflict_resolutions`, unless the merge is forced., defaults to None
    :type conflicts: List[PermittedFieldConflict], optional
    :param source_identical_to_target: True when the merge/rebase would be a no-op, i.e. the merged result is identical to the source branch tip. The rebase endpoint rejects in this case., defaults to None
    :type source_identical_to_target: bool, optional
    :param source_tip_version_id: Tip version of the source branch (the rebased branch for a rebase) the preview was computed from., defaults to None
    :type source_tip_version_id: str, optional
    :param target_tip_version_id: Tip version of the target branch (main for a rebase) the preview was computed from., defaults to None
    :type target_tip_version_id: str, optional
    :param merge_error: Why the merge doesn't combine into a valid configuration while conflicts are left to resolve. The preview then shows the branch the merge writes unchanged., defaults to None
    :type merge_error: PermittedMergePreviewResponseModelMergeError, optional
    """

    agent_id: str = Field(description="The ID of the agent")
    name: str = Field(description="The name of the agent")
    conversation_config: PermittedConversationalConfigApiModel
    metadata: PermittedAgentMetadataResponseModel
    platform_settings: Optional[PermittedAgentPlatformSettingsResponseModel] = Field(
        default=None
    )
    phone_numbers: Optional[PermittedMergePreviewResponseModelPhoneNumbers] = Field(
        default=None, description="The phone numbers of the agent"
    )
    whatsapp_accounts: Optional[PermittedMergePreviewResponseModelWhatsappAccounts] = (
        Field(default=None, description="WhatsApp accounts assigned to the agent")
    )
    workflow: Optional[PermittedMergePreviewResponseModelWorkflow] = Field(
        default=None, description="The workflow of the agent"
    )
    access_info: Optional[PermittedResourceAccessInfo] = Field(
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
    procedures: Optional[PermittedMergePreviewResponseModelProcedures] = Field(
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
    conflicts: Optional[List[PermittedFieldConflict]] = Field(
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
    merge_error: Optional[PermittedMergePreviewResponseModelMergeError] = Field(
        default=None,
        description="Why the merge doesn't combine into a valid configuration while conflicts are left to resolve. The preview then shows the branch the merge writes unchanged.",
    )
