from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .dub_order_item_request import DubOrderItemRequest
from .subtitle_order_item_request import SubtitleOrderItemRequest
from .transcription_order_item_request import TranscriptionOrderItemRequest


# fernMode variant type for a shared-component member of OrderItemRequestOutput
class OrderItemRequestOutput_Dub(DubOrderItemRequest):
    kind: Literal["dub"] = Field(default="dub", description="The type of order item.")


# fernMode variant type for a shared-component member of OrderItemRequestOutput
class OrderItemRequestOutput_Subtitles(SubtitleOrderItemRequest):
    kind: Literal["subtitles"] = Field(
        default="subtitles", description="The type of order item."
    )


# fernMode variant type for a shared-component member of OrderItemRequestOutput
class OrderItemRequestOutput_Transcription(TranscriptionOrderItemRequest):
    kind: Literal["transcription"] = Field(
        default="transcription", description="The type of order item."
    )


# Union type for OrderItemRequestOutput
# Pydantic selects the member by the value of its "kind" field
OrderItemRequestOutput = Annotated[
    Union[
        OrderItemRequestOutput_Dub,
        OrderItemRequestOutput_Subtitles,
        OrderItemRequestOutput_Transcription,
    ],
    Field(discriminator="kind"),
]
# TypeAdapter for runtime validation of OrderItemRequestOutput
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OrderItemRequestOutput_adapter: TypeAdapter[Any] = TypeAdapter(OrderItemRequestOutput)
