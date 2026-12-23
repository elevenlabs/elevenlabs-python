from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .gpt_image_1_request import GptImage1Request
from .gpt_image_15_request import GptImage15Request
from .gpt_image_2_request import GptImage2Request
from .gpt_image_25_sunburst_request import GptImage25SunburstRequest
from .gpt_image_25_flare_request import GptImage25FlareRequest
from .gpt_image_26_sunburst_request import GptImage26SunburstRequest
from .gpt_image_26_flare_request import GptImage26FlareRequest
from .gemini_25_flash_image_request import Gemini25FlashImageRequest
from .gemini_3_pro_image_request import Gemini3ProImageRequest
from .gemini_31_flash_image_request import Gemini31FlashImageRequest
from .gemini_31_flash_lite_image_request import Gemini31FlashLiteImageRequest
from .bytedance_seedream_5_lite_request import BytedanceSeedream5LiteRequest
from .bytedance_seedream_5_pro_request import BytedanceSeedream5ProRequest


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_GptImage_1(GptImage1Request):
    model_id: Literal["gpt-image-1"] = Field(
        default="gpt-image-1", description="The model to use for the generation."
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_GptImage_1_5(GptImage15Request):
    model_id: Literal["gpt-image-1.5"] = Field(
        default="gpt-image-1.5", description="The model to use for the generation."
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_GptImage_2(GptImage2Request):
    model_id: Literal["gpt-image-2"] = Field(
        default="gpt-image-2", description="The model to use for the generation."
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_GptImage_2_5Sunburst(GptImage25SunburstRequest):
    model_id: Literal["gpt-image-2.5-sunburst"] = Field(
        default="gpt-image-2.5-sunburst",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_GptImage_2_5Flare(GptImage25FlareRequest):
    model_id: Literal["gpt-image-2.5-flare"] = Field(
        default="gpt-image-2.5-flare",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_GptImage_2_6Sunburst(GptImage26SunburstRequest):
    model_id: Literal["gpt-image-2.6-sunburst"] = Field(
        default="gpt-image-2.6-sunburst",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_GptImage_2_6Flare(GptImage26FlareRequest):
    model_id: Literal["gpt-image-2.6-flare"] = Field(
        default="gpt-image-2.6-flare",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_Gemini_2_5FlashImage(Gemini25FlashImageRequest):
    model_id: Literal["gemini-2.5-flash-image"] = Field(
        default="gemini-2.5-flash-image",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_Gemini_3ProImage(Gemini3ProImageRequest):
    model_id: Literal["gemini-3-pro-image"] = Field(
        default="gemini-3-pro-image", description="The model to use for the generation."
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_Gemini_3_1FlashImage(Gemini31FlashImageRequest):
    model_id: Literal["gemini-3.1-flash-image"] = Field(
        default="gemini-3.1-flash-image",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_Gemini_3_1FlashLiteImage(Gemini31FlashLiteImageRequest):
    model_id: Literal["gemini-3.1-flash-lite-image"] = Field(
        default="gemini-3.1-flash-lite-image",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_BytedanceSeedream_5Lite(BytedanceSeedream5LiteRequest):
    model_id: Literal["bytedance-seedream-5-lite"] = Field(
        default="bytedance-seedream-5-lite",
        description="The model to use for the generation.",
    )


# fernMode variant type for a shared-component member of ImageGenerationRequest
class ImageGenerationRequest_BytedanceSeedream_5Pro(BytedanceSeedream5ProRequest):
    model_id: Literal["bytedance-seedream-5-pro"] = Field(
        default="bytedance-seedream-5-pro",
        description="The model to use for the generation.",
    )


# Union type for ImageGenerationRequest
# Pydantic selects the member by the value of its "model_id" field
ImageGenerationRequest = Annotated[
    Union[
        ImageGenerationRequest_GptImage_1,
        ImageGenerationRequest_GptImage_1_5,
        ImageGenerationRequest_GptImage_2,
        ImageGenerationRequest_GptImage_2_5Sunburst,
        ImageGenerationRequest_GptImage_2_5Flare,
        ImageGenerationRequest_GptImage_2_6Sunburst,
        ImageGenerationRequest_GptImage_2_6Flare,
        ImageGenerationRequest_Gemini_2_5FlashImage,
        ImageGenerationRequest_Gemini_3ProImage,
        ImageGenerationRequest_Gemini_3_1FlashImage,
        ImageGenerationRequest_Gemini_3_1FlashLiteImage,
        ImageGenerationRequest_BytedanceSeedream_5Lite,
        ImageGenerationRequest_BytedanceSeedream_5Pro,
    ],
    Field(discriminator="model_id"),
]
# TypeAdapter for runtime validation of ImageGenerationRequest
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ImageGenerationRequest_adapter: TypeAdapter[Any] = TypeAdapter(ImageGenerationRequest)
