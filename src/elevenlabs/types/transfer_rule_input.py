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
from .twilio_transfer_input import TwilioTransferInput
from .sip_transfer_input import SipTransferInput
from .exotel_transfer_input import ExotelTransferInput


# fernMode variant type for a shared-component member of TransferRuleInputProviderConfigsItem
class TransferRuleInputProviderConfigsItem_Twilio(TwilioTransferInput):
    type: Literal["twilio"] = Field(default="twilio")


# fernMode variant type for a shared-component member of TransferRuleInputProviderConfigsItem
class TransferRuleInputProviderConfigsItem_SipTrunk(SipTransferInput):
    type: Literal["sip_trunk"] = Field(default="sip_trunk")


# fernMode variant type for a shared-component member of TransferRuleInputProviderConfigsItem
class TransferRuleInputProviderConfigsItem_Exotel(ExotelTransferInput):
    type: Literal["exotel"] = Field(default="exotel")


# Union type for TransferRuleInputProviderConfigsItem
# Pydantic selects the member by the value of its "type" field
TransferRuleInputProviderConfigsItem = Annotated[
    Union[
        TransferRuleInputProviderConfigsItem_Twilio,
        TransferRuleInputProviderConfigsItem_SipTrunk,
        TransferRuleInputProviderConfigsItem_Exotel,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferRuleInputProviderConfigsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferRuleInputProviderConfigsItem_adapter: TypeAdapter[Any] = TypeAdapter(
    TransferRuleInputProviderConfigsItem
)


class TransferRuleInput(BaseModel):
    """TransferRuleInput

    :param provider_configs: At most one transfer configuration per telephony provider. A provider without an entry cannot use this transfer rule.
    :type provider_configs: List[TransferRuleInputProviderConfigsItem]
    :param condition: When the agent should pick this transfer. Supports dynamic variables.
    :type condition: str
    """

    provider_configs: List[TransferRuleInputProviderConfigsItem] = Field(
        description="At most one transfer configuration per telephony provider. A provider without an entry cannot use this transfer rule."
    )
    condition: str = Field(
        description="When the agent should pick this transfer. Supports dynamic variables."
    )
