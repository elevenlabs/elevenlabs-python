from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .eleven_flash_v_25_request import ElevenFlashV25Request
from .eleven_multilingual_v_2_request import ElevenMultilingualV2Request
from .eleven_v_3_request import ElevenV3Request


# fernMode variant type for a shared-component member of TextToSpeechGenerationRequest
class TextToSpeechGenerationRequest_ElevenFlashV2_5(ElevenFlashV25Request):
    model_id: Literal["eleven_flash_v2_5"] = Field(
        default="eleven_flash_v2_5", description="The model to use for the generation."
    )


# fernMode variant type for a shared-component member of TextToSpeechGenerationRequest
class TextToSpeechGenerationRequest_ElevenMultilingualV2(ElevenMultilingualV2Request):
    model_id: Literal["eleven_multilingual_v2"] = Field(
        default="eleven_multilingual_v2",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of TextToSpeechGenerationRequest
class TextToSpeechGenerationRequest_ElevenV3(ElevenV3Request):
    model_id: Literal["eleven_v3"] = Field(
        default="eleven_v3", description="The model to use for the generation."
    )


# Union type for TextToSpeechGenerationRequest
# Pydantic selects the member by the value of its "model_id" field
TextToSpeechGenerationRequest = Annotated[
    Union[
        TextToSpeechGenerationRequest_ElevenFlashV2_5,
        TextToSpeechGenerationRequest_ElevenMultilingualV2,
        TextToSpeechGenerationRequest_ElevenV3,
    ],
    Field(discriminator="model_id"),
]
# TypeAdapter for runtime validation of TextToSpeechGenerationRequest
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TextToSpeechGenerationRequest_adapter: TypeAdapter[Any] = TypeAdapter(
    TextToSpeechGenerationRequest
)
