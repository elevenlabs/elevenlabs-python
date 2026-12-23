from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .creatify_aurora_request import CreatifyAuroraRequest
from .creatify_aurora_2_request import CreatifyAurora2Request
from .veo_31_request import Veo31Request
from .veo_31_fast_request import Veo31FastRequest
from .bytedance_seedance_2_request import BytedanceSeedance2Request
from .bytedance_seedance_2_fast_request import BytedanceSeedance2FastRequest
from .bytedance_seedance_2_mini_request import BytedanceSeedance2MiniRequest
from .bytedance_seedance_25_request import BytedanceSeedance25Request


# fernMode variant type for a shared-component member of VideoGenerationRequest
class VideoGenerationRequest_CreatifyAurora(CreatifyAuroraRequest):
    model_id: Literal["creatify-aurora"] = Field(
        default="creatify-aurora", description="The model to use for the generation."
    )


# fernMode variant type for a shared-component member of VideoGenerationRequest
class VideoGenerationRequest_CreatifyAurora_2(CreatifyAurora2Request):
    model_id: Literal["creatify-aurora-2"] = Field(
        default="creatify-aurora-2", description="The model to use for the generation."
    )


# fernMode variant type for a shared-component member of VideoGenerationRequest
class VideoGenerationRequest_Veo_3_1Generate_001(Veo31Request):
    model_id: Literal["veo-3.1-generate-001"] = Field(
        default="veo-3.1-generate-001",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of VideoGenerationRequest
class VideoGenerationRequest_Veo_3_1FastGenerate_001(Veo31FastRequest):
    model_id: Literal["veo-3.1-fast-generate-001"] = Field(
        default="veo-3.1-fast-generate-001",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of VideoGenerationRequest
class VideoGenerationRequest_BytedanceSeedanceV2(BytedanceSeedance2Request):
    model_id: Literal["bytedance-seedance-v2"] = Field(
        default="bytedance-seedance-v2",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of VideoGenerationRequest
class VideoGenerationRequest_BytedanceSeedanceV2Fast(BytedanceSeedance2FastRequest):
    model_id: Literal["bytedance-seedance-v2-fast"] = Field(
        default="bytedance-seedance-v2-fast",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of VideoGenerationRequest
class VideoGenerationRequest_BytedanceSeedanceV2Mini(BytedanceSeedance2MiniRequest):
    model_id: Literal["bytedance-seedance-v2-mini"] = Field(
        default="bytedance-seedance-v2-mini",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of VideoGenerationRequest
class VideoGenerationRequest_BytedanceSeedanceV2_5(BytedanceSeedance25Request):
    model_id: Literal["bytedance-seedance-v2.5"] = Field(
        default="bytedance-seedance-v2.5",
        description="The model to use for the generation.",
    )


# Union type for VideoGenerationRequest
# Pydantic selects the member by the value of its "model_id" field
VideoGenerationRequest = Annotated[
    Union[
        VideoGenerationRequest_CreatifyAurora,
        VideoGenerationRequest_CreatifyAurora_2,
        VideoGenerationRequest_Veo_3_1Generate_001,
        VideoGenerationRequest_Veo_3_1FastGenerate_001,
        VideoGenerationRequest_BytedanceSeedanceV2,
        VideoGenerationRequest_BytedanceSeedanceV2Fast,
        VideoGenerationRequest_BytedanceSeedanceV2Mini,
        VideoGenerationRequest_BytedanceSeedanceV2_5,
    ],
    Field(discriminator="model_id"),
]
# TypeAdapter for runtime validation of VideoGenerationRequest
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

VideoGenerationRequest_adapter: TypeAdapter[Any] = TypeAdapter(VideoGenerationRequest)
