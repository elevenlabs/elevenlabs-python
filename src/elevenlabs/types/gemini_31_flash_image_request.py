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

Gemini31FlashImageRequestModelId = typing.Union[
    typing.Literal["gemini-3.1-flash-image"], typing.Any
]

Gemini31FlashImageRequestAspectRatio = typing.Union[
    typing.Literal[
        "auto",
        "1:1",
        "2:3",
        "3:2",
        "3:4",
        "4:3",
        "4:5",
        "5:4",
        "9:16",
        "16:9",
        "21:9",
        "1:4",
        "4:1",
        "1:8",
        "8:1",
    ],
    typing.Any,
]

Gemini31FlashImageRequestResolution = typing.Union[
    typing.Literal["512", "1K", "2K", "4K"], typing.Any
]


class Gemini31FlashImageRequest(BaseModel):
    """Request body for the Google Gemini 3.1 Flash image model.

    :param webhook: Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint., defaults to None
    :type webhook: WebhookTarget, optional
    :param prompt: A text description of the image to generate.
    :type prompt: str
    :param model_id: The model to use for the generation.
    :type model_id: Gemini31FlashImageRequestModelId
    :param images: Up to 14 reference images to edit or draw from., defaults to None
    :type images: List[ImageReference], optional
    :param aspect_ratio: The aspect ratio of the output image. With `auto`, the model picks an aspect ratio based on the inputs., defaults to None
    :type aspect_ratio: Gemini31FlashImageRequestAspectRatio, optional
    :param resolution: The resolution of the output image., defaults to None
    :type resolution: Gemini31FlashImageRequestResolution, optional
    """

    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint.",
    )
    prompt: str = Field(description="A text description of the image to generate.")
    model_id: Gemini31FlashImageRequestModelId = Field(
        default="gemini-3.1-flash-image",
        description="The model to use for the generation.",
    )
    images: Optional[List[ImageReference]] = Field(
        default=None, description="Up to 14 reference images to edit or draw from."
    )
    aspect_ratio: Optional[Gemini31FlashImageRequestAspectRatio] = Field(
        default=None,
        description="The aspect ratio of the output image. With `auto`, the model picks an aspect ratio based on the inputs.",
    )
    resolution: Optional[Gemini31FlashImageRequestResolution] = Field(
        default=None, description="The resolution of the output image."
    )
