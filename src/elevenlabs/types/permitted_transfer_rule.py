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
from .permitted_twilio_transfer import PermittedTwilioTransfer
from .permitted_sip_transfer import PermittedSipTransfer
from .permitted_exotel_transfer import PermittedExotelTransfer


# fernMode variant type for a shared-component member of PermittedTransferRuleProviderConfigsItem
class PermittedTransferRuleProviderConfigsItem_Twilio(PermittedTwilioTransfer):
    type: Literal["twilio"] = Field(default="twilio")


# fernMode variant type for a shared-component member of PermittedTransferRuleProviderConfigsItem
class PermittedTransferRuleProviderConfigsItem_SipTrunk(PermittedSipTransfer):
    type: Literal["sip_trunk"] = Field(default="sip_trunk")


# fernMode variant type for a shared-component member of PermittedTransferRuleProviderConfigsItem
class PermittedTransferRuleProviderConfigsItem_Exotel(PermittedExotelTransfer):
    type: Literal["exotel"] = Field(default="exotel")


# Union type for PermittedTransferRuleProviderConfigsItem
# Pydantic selects the member by the value of its "type" field
PermittedTransferRuleProviderConfigsItem = Annotated[
    Union[
        PermittedTransferRuleProviderConfigsItem_Twilio,
        PermittedTransferRuleProviderConfigsItem_SipTrunk,
        PermittedTransferRuleProviderConfigsItem_Exotel,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PermittedTransferRuleProviderConfigsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTransferRuleProviderConfigsItem_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTransferRuleProviderConfigsItem
)


class PermittedTransferRule(BaseModel):
    """PermittedTransferRule

    :param provider_configs: At most one transfer configuration per telephony provider. A provider without an entry cannot use this transfer rule.
    :type provider_configs: List[PermittedTransferRuleProviderConfigsItem]
    :param condition: When the agent should pick this transfer. Supports dynamic variables.
    :type condition: str
    """

    provider_configs: List[PermittedTransferRuleProviderConfigsItem] = Field(
        description="At most one transfer configuration per telephony provider. A provider without an entry cannot use this transfer rule."
    )
    condition: str = Field(
        description="When the agent should pick this transfer. Supports dynamic variables."
    )
