from __future__ import annotations
import typing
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
from .audio_reference import AudioReference, AudioReference_adapter
from .inline_audio_reference import InlineAudioReference

CreatifyAuroraRequestModelId = typing.Union[
    typing.Literal["creatify-aurora"], typing.Any
]

CreatifyAuroraRequestResolution = typing.Union[
    typing.Literal["480p", "720p"], typing.Any
]


class CreatifyAuroraRequest(BaseModel):
    """Request body for the Creatify Aurora lipsync video model.

    :param webhook: Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint., defaults to None
    :type webhook: WebhookTarget, optional
    :param model_id: The model to use for the generation.
    :type model_id: CreatifyAuroraRequestModelId
    :param image: image
    :type image: ImageReference
    :param audio: audio
    :type audio: AudioReference
    :param resolution: The resolution of the output video., defaults to None
    :type resolution: CreatifyAuroraRequestResolution, optional
    :param guidance_scale: How strongly the generation adheres to the input image. Omit to use the model's default., defaults to None
    :type guidance_scale: float, optional
    :param audio_guidance_scale: How strongly the lip movements adhere to the audio. Omit to use the model's default., defaults to None
    :type audio_guidance_scale: float, optional
    """

    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint.",
    )
    model_id: CreatifyAuroraRequestModelId = Field(
        default="creatify-aurora", description="The model to use for the generation."
    )
    image: ImageReference
    audio: AudioReference
    resolution: Optional[CreatifyAuroraRequestResolution] = Field(
        default=None, description="The resolution of the output video."
    )
    guidance_scale: Optional[float] = Field(
        default=None,
        description="How strongly the generation adheres to the input image. Omit to use the model's default.",
    )
    audio_guidance_scale: Optional[float] = Field(
        default=None,
        description="How strongly the lip movements adhere to the audio. Omit to use the model's default.",
    )
