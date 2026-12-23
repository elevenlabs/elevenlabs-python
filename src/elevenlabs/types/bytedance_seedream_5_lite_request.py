from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .webhook_target import WebhookTarget, WebhookTarget_adapter
from .webhook_target_all import WebhookTargetAll
from .webhook_target_ids import WebhookTargetIds
from .image_reference import ImageReference, ImageReference_adapter
from .generation_reference import GenerationReference
from .static_asset_reference import StaticAssetReference
from .inline_image_reference import InlineImageReference

BytedanceSeedream5LiteRequestAspectRatio = typing.Union[
    typing.Literal["auto", "1:1", "3:4", "16:9", "4:3", "9:16"], typing.Any
]

BytedanceSeedream5LiteRequestModelId = typing.Union[
    typing.Literal["bytedance-seedream-5-lite"], typing.Any
]

BytedanceSeedream5LiteRequestResolution = typing.Union[
    typing.Literal["2K", "3K"], typing.Any
]


class BytedanceSeedream5LiteRequest(BaseModel):
    """Request body for the ByteDance Seedream 5.0 Lite image model. ByteDance models are disabled by default and require explicit approval before use. Contact support to request access.

    :param webhook: Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint., defaults to None
    :type webhook: WebhookTarget, optional
    :param prompt: A text description of the image to generate.
    :type prompt: str
    :param images: Up to 10 reference images to edit or draw from., defaults to None
    :type images: List[ImageReference], optional
    :param aspect_ratio: The aspect ratio of the output image. With `auto`, the model picks an aspect ratio based on the inputs., defaults to None
    :type aspect_ratio: BytedanceSeedream5LiteRequestAspectRatio, optional
    :param seed: A seed for reproducible generation: the same seed and inputs give similar output across generations. Omit for random., defaults to None
    :type seed: int, optional
    :param model_id: The model to use for the generation.
    :type model_id: BytedanceSeedream5LiteRequestModelId
    :param resolution: The resolution of the output image., defaults to None
    :type resolution: BytedanceSeedream5LiteRequestResolution, optional
    """

    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint.",
    )
    prompt: str = Field(description="A text description of the image to generate.")
    images: Optional[List[ImageReference]] = Field(
        default=None, description="Up to 10 reference images to edit or draw from."
    )
    aspect_ratio: Optional[BytedanceSeedream5LiteRequestAspectRatio] = Field(
        default=None,
        description="The aspect ratio of the output image. With `auto`, the model picks an aspect ratio based on the inputs.",
    )
    seed: Optional[int] = Field(
        default=None,
        description="A seed for reproducible generation: the same seed and inputs give similar output across generations. Omit for random.",
    )
    model_id: BytedanceSeedream5LiteRequestModelId = Field(
        default="bytedance-seedream-5-lite",
        description="The model to use for the generation.",
    )
    resolution: Optional[BytedanceSeedream5LiteRequestResolution] = Field(
        default=None, description="The resolution of the output image."
    )
