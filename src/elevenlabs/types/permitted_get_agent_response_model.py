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
from .withheld import Withheld
from .get_phone_number_twilio_response_model import GetPhoneNumberTwilioResponseModel
from .get_phone_number_exotel_response_model import GetPhoneNumberExotelResponseModel
from .get_phone_number_sip_trunk_response_model import (
    GetPhoneNumberSipTrunkResponseModel,
)
from .get_whats_app_account_response import GetWhatsAppAccountResponse
from .permitted_agent_workflow_response_model import PermittedAgentWorkflowResponseModel
from .procedure_ref_response_model import ProcedureRefResponseModel


# fernMode variant type for a shared-component member of PhoneNumbers11
class PhoneNumbers11_Twilio(GetPhoneNumberTwilioResponseModel):
    provider: Literal["twilio"] = Field(default="twilio", description="Phone provider")


# fernMode variant type for a shared-component member of PhoneNumbers11
class PhoneNumbers11_Exotel(GetPhoneNumberExotelResponseModel):
    provider: Literal["exotel"] = Field(default="exotel", description="Phone provider")


# fernMode variant type for a shared-component member of PhoneNumbers11
class PhoneNumbers11_SipTrunk(GetPhoneNumberSipTrunkResponseModel):
    provider: Literal["sip_trunk"] = Field(
        default="sip_trunk", description="Phone provider"
    )


# Union type for PhoneNumbers11
# Pydantic selects the member by the value of its "provider" field
PhoneNumbers11 = Annotated[
    Union[PhoneNumbers11_Twilio, PhoneNumbers11_Exotel, PhoneNumbers11_SipTrunk],
    Field(discriminator="provider"),
]
# TypeAdapter for runtime validation of PhoneNumbers11
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PhoneNumbers11_adapter: TypeAdapter[Any] = TypeAdapter(PhoneNumbers11)


# Union type for PermittedGetAgentResponseModelPhoneNumbers
# Pydantic will attempt to validate against each type in order
PermittedGetAgentResponseModelPhoneNumbers = Union[List[PhoneNumbers11], Withheld]
# TypeAdapter for runtime validation of PermittedGetAgentResponseModelPhoneNumbers
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedGetAgentResponseModelPhoneNumbers_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedGetAgentResponseModelPhoneNumbers
)


# Union type for PermittedGetAgentResponseModelWhatsappAccounts
# Pydantic will attempt to validate against each type in order
PermittedGetAgentResponseModelWhatsappAccounts = Union[
    List[GetWhatsAppAccountResponse], Withheld
]
# TypeAdapter for runtime validation of PermittedGetAgentResponseModelWhatsappAccounts
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedGetAgentResponseModelWhatsappAccounts_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedGetAgentResponseModelWhatsappAccounts
)


# Union type for PermittedGetAgentResponseModelWorkflow
# Pydantic will attempt to validate against each type in order
PermittedGetAgentResponseModelWorkflow = Union[
    PermittedAgentWorkflowResponseModel, Withheld
]
# TypeAdapter for runtime validation of PermittedGetAgentResponseModelWorkflow
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedGetAgentResponseModelWorkflow_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedGetAgentResponseModelWorkflow
)


# Union type for PermittedGetAgentResponseModelProcedures
# Pydantic will attempt to validate against each type in order
PermittedGetAgentResponseModelProcedures = Union[
    Dict[str, ProcedureRefResponseModel], Withheld
]
# TypeAdapter for runtime validation of PermittedGetAgentResponseModelProcedures
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedGetAgentResponseModelProcedures_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedGetAgentResponseModelProcedures
)


class PermittedGetAgentResponseModel(BaseModel):
    """PermittedGetAgentResponseModel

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
    :type phone_numbers: PermittedGetAgentResponseModelPhoneNumbers, optional
    :param whatsapp_accounts: WhatsApp accounts assigned to the agent, defaults to None
    :type whatsapp_accounts: PermittedGetAgentResponseModelWhatsappAccounts, optional
    :param workflow: The workflow of the agent, defaults to None
    :type workflow: PermittedGetAgentResponseModelWorkflow, optional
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
    :type procedures: PermittedGetAgentResponseModelProcedures, optional
    :param default_hold_audio_url: URL of the default hold tone played to queued callers when no custom hold audio is uploaded, so the dashboard can preview it., defaults to None
    :type default_hold_audio_url: str, optional
    """

    agent_id: str = Field(description="The ID of the agent")
    name: str = Field(description="The name of the agent")
    conversation_config: PermittedConversationalConfigApiModel
    metadata: PermittedAgentMetadataResponseModel
    platform_settings: Optional[PermittedAgentPlatformSettingsResponseModel] = Field(
        default=None
    )
    phone_numbers: Optional[PermittedGetAgentResponseModelPhoneNumbers] = Field(
        default=None, description="The phone numbers of the agent"
    )
    whatsapp_accounts: Optional[PermittedGetAgentResponseModelWhatsappAccounts] = Field(
        default=None, description="WhatsApp accounts assigned to the agent"
    )
    workflow: Optional[PermittedGetAgentResponseModelWorkflow] = Field(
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
    procedures: Optional[PermittedGetAgentResponseModelProcedures] = Field(
        default=None, description="Procedures keyed by procedure_id."
    )
    default_hold_audio_url: Optional[str] = Field(
        default=None,
        description="URL of the default hold tone played to queued callers when no custom hold audio is uploaded, so the dashboard can preview it.",
    )
