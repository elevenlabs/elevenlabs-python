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

GptImage25SunburstRequestQuality = typing.Union[
    typing.Literal["low", "medium", "high", "xhigh", "max"], typing.Any
]

GptImage25SunburstRequestAspectRatio = typing.Union[
    typing.Literal[
        "auto",
        "1:1",
        "4:5",
        "5:4",
        "3:4",
        "4:3",
        "2:3",
        "3:2",
        "1:2",
        "2:1",
        "9:16",
        "16:9",
        "21:9",
        "1:3",
        "3:1",
    ],
    typing.Any,
]

GptImage25SunburstRequestResolution = typing.Union[
    typing.Literal["1K", "2K", "4K"], typing.Any
]

GptImage25SunburstRequestBackground = typing.Union[
    typing.Literal["transparent", "opaque", "auto"], typing.Any
]

GptImage25SunburstRequestModelId = typing.Union[
    typing.Literal["gpt-image-2.5-sunburst"], typing.Any
]


class GptImage25SunburstRequest(BaseModel):
    """Request body for the OpenAI GPT Image 2.5 Sunburst model.

    :param webhook: Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint., defaults to None
    :type webhook: WebhookTarget, optional
    :param prompt: A text description of the image to generate.
    :type prompt: str
    :param images: Up to 10 reference images to edit or draw from., defaults to None
    :type images: List[ImageReference], optional
    :param mask: An image whose fully transparent areas mark where the first reference image may be edited; requires `images`., defaults to None
    :type mask: ImageReference, optional
    :param quality: The quality of the output image., defaults to None
    :type quality: GptImage25SunburstRequestQuality, optional
    :param aspect_ratio: The aspect ratio of the output image. With `auto`, the model picks an aspect ratio based on the inputs., defaults to None
    :type aspect_ratio: GptImage25SunburstRequestAspectRatio, optional
    :param resolution: The resolution of the output image., defaults to None
    :type resolution: GptImage25SunburstRequestResolution, optional
    :param background: The background of the output image. With `auto`, the model picks the background that suits the image., defaults to None
    :type background: GptImage25SunburstRequestBackground, optional
    :param model_id: The model to use for the generation.
    :type model_id: GptImage25SunburstRequestModelId
    """

    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint.",
    )
    prompt: str = Field(description="A text description of the image to generate.")
    images: Optional[List[ImageReference]] = Field(
        default=None, description="Up to 10 reference images to edit or draw from."
    )
    mask: Optional[ImageReference] = Field(
        default=None,
        description="An image whose fully transparent areas mark where the first reference image may be edited; requires `images`.",
    )
    quality: Optional[GptImage25SunburstRequestQuality] = Field(
        default=None, description="The quality of the output image."
    )
    aspect_ratio: Optional[GptImage25SunburstRequestAspectRatio] = Field(
        default=None,
        description="The aspect ratio of the output image. With `auto`, the model picks an aspect ratio based on the inputs.",
    )
    resolution: Optional[GptImage25SunburstRequestResolution] = Field(
        default=None, description="The resolution of the output image."
    )
    background: Optional[GptImage25SunburstRequestBackground] = Field(
        default=None,
        description="The background of the output image. With `auto`, the model picks the background that suits the image.",
    )
    model_id: GptImage25SunburstRequestModelId = Field(
        default="gpt-image-2.5-sunburst",
        description="The model to use for the generation.",
    )
