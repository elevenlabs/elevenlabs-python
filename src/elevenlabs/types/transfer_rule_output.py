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
from .twilio_transfer_output import TwilioTransferOutput
from .sip_transfer_output import SipTransferOutput
from .exotel_transfer_output import ExotelTransferOutput


# fernMode variant type for a shared-component member of TransferRuleOutputProviderConfigsItem
class TransferRuleOutputProviderConfigsItem_Twilio(TwilioTransferOutput):
    type: Literal["twilio"] = Field(default="twilio")


# fernMode variant type for a shared-component member of TransferRuleOutputProviderConfigsItem
class TransferRuleOutputProviderConfigsItem_SipTrunk(SipTransferOutput):
    type: Literal["sip_trunk"] = Field(default="sip_trunk")


# fernMode variant type for a shared-component member of TransferRuleOutputProviderConfigsItem
class TransferRuleOutputProviderConfigsItem_Exotel(ExotelTransferOutput):
    type: Literal["exotel"] = Field(default="exotel")


# Union type for TransferRuleOutputProviderConfigsItem
# Pydantic selects the member by the value of its "type" field
TransferRuleOutputProviderConfigsItem = Annotated[
    Union[
        TransferRuleOutputProviderConfigsItem_Twilio,
        TransferRuleOutputProviderConfigsItem_SipTrunk,
        TransferRuleOutputProviderConfigsItem_Exotel,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferRuleOutputProviderConfigsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferRuleOutputProviderConfigsItem_adapter: TypeAdapter[Any] = TypeAdapter(
    TransferRuleOutputProviderConfigsItem
)


class TransferRuleOutput(BaseModel):
    """TransferRuleOutput

    :param provider_configs: At most one transfer configuration per telephony provider. A provider without an entry cannot use this transfer rule.
    :type provider_configs: List[TransferRuleOutputProviderConfigsItem]
    :param condition: When the agent should pick this transfer. Supports dynamic variables.
    :type condition: str
    """

    provider_configs: List[TransferRuleOutputProviderConfigsItem] = Field(
        description="At most one transfer configuration per telephony provider. A provider without an entry cannot use this transfer rule."
    )
    condition: str = Field(
        description="When the agent should pick this transfer. Supports dynamic variables."
    )
