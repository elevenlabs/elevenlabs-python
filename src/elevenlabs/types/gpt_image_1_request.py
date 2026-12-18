from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .webhook_target import WebhookTarget, WebhookTarget_adapter
from .webhook_target_all import WebhookTargetAll
from .webhook_target_ids import WebhookTargetIds
from .image_reference import ImageReference, ImageReference_adapter
from .generation_reference import GenerationReference
from .static_asset_reference import StaticAssetReference
from .inline_image_reference import InlineImageReference

GptImage1RequestQuality = typing.Union[
    typing.Literal["low", "medium", "high"], typing.Any
]

GptImage1RequestBackground = typing.Union[
    typing.Literal["transparent", "opaque", "auto"], typing.Any
]

GptImage1RequestAspectRatio = typing.Union[
    typing.Literal["1:1", "3:2", "2:3"], typing.Any
]

GptImage1RequestModelId = typing.Union[typing.Literal["gpt-image-1"], typing.Any]


class GptImage1Request(BaseModel):
    """Request body for the OpenAI GPT Image 1 model. This model was retired on October 23, 2026, and requests that name it are refused. Use `gpt-image-2.5-sunburst` instead.

    :param webhook: Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint., defaults to None
    :type webhook: WebhookTarget, optional
    :param prompt: A text description of the image to generate.
    :type prompt: str
    :param images: Up to 5 reference images to edit or draw from., defaults to None
    :type images: List[ImageReference], optional
    :param mask: An image whose fully transparent areas mark where the first reference image may be edited; requires `images`., defaults to None
    :type mask: ImageReference, optional
    :param quality: The quality of the output image., defaults to None
    :type quality: GptImage1RequestQuality, optional
    :param background: The background of the output image. With `auto`, the model picks the background that suits the image., defaults to None
    :type background: GptImage1RequestBackground, optional
    :param aspect_ratio: The aspect ratio of the output image., defaults to None
    :type aspect_ratio: GptImage1RequestAspectRatio, optional
    :param model_id: The model to use for the generation.
    :type model_id: GptImage1RequestModelId
    """

    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint.",
    )
    prompt: str = Field(description="A text description of the image to generate.")
    images: Optional[List[ImageReference]] = Field(
        default=None, description="Up to 5 reference images to edit or draw from."
    )
    mask: Optional[ImageReference] = Field(
        default=None,
        description="An image whose fully transparent areas mark where the first reference image may be edited; requires `images`.",
    )
    quality: Optional[GptImage1RequestQuality] = Field(
        default=None, description="The quality of the output image."
    )
    background: Optional[GptImage1RequestBackground] = Field(
        default=None,
        description="The background of the output image. With `auto`, the model picks the background that suits the image.",
    )
    aspect_ratio: Optional[GptImage1RequestAspectRatio] = Field(
        default=None, description="The aspect ratio of the output image."
    )
    model_id: GptImage1RequestModelId = Field(
        default="gpt-image-1", description="The model to use for the generation."
    )
