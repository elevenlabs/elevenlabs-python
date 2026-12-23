from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .webhook_target_all import WebhookTargetAll
from .webhook_target_ids import WebhookTargetIds


# fernMode variant type for a shared-component member of WebhookTarget
class WebhookTarget_All(WebhookTargetAll):
    type: Literal["all"] = Field(
        default="all",
        description="Send the result to all of the workspace's configured flows webhooks.",
    )


# fernMode variant type for a shared-component member of WebhookTarget
class WebhookTarget_Ids(WebhookTargetIds):
    type: Literal["ids"] = Field(
        default="ids", description="Send the result to the listed flows webhooks."
    )


# Union type for WebhookTarget
# Pydantic selects the member by the value of its "type" field
WebhookTarget = Annotated[
    Union[WebhookTarget_All, WebhookTarget_Ids], Field(discriminator="type")
]
# TypeAdapter for runtime validation of WebhookTarget
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WebhookTarget_adapter: TypeAdapter[Any] = TypeAdapter(WebhookTarget)
