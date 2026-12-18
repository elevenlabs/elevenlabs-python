from __future__ import annotations
import typing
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
from .audio_reference import AudioReference, AudioReference_adapter
from .inline_audio_reference import InlineAudioReference

CreatifyAurora2RequestModelId = typing.Union[
    typing.Literal["creatify-aurora-2"], typing.Any
]

CreatifyAurora2RequestResolution = typing.Union[
    typing.Literal["480p", "720p", "1080p", "2K"], typing.Any
]


class CreatifyAurora2Request(BaseModel):
    """Request body for the Creatify Aurora 2.0 lipsync video model.

    :param webhook: Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint., defaults to None
    :type webhook: WebhookTarget, optional
    :param model_id: The model to use for the generation.
    :type model_id: CreatifyAurora2RequestModelId
    :param image: image
    :type image: ImageReference
    :param audio: audio
    :type audio: AudioReference
    :param resolution: The resolution of the output video., defaults to None
    :type resolution: CreatifyAurora2RequestResolution, optional
    """

    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint.",
    )
    model_id: CreatifyAurora2RequestModelId = Field(
        default="creatify-aurora-2", description="The model to use for the generation."
    )
    image: ImageReference
    audio: AudioReference
    resolution: Optional[CreatifyAurora2RequestResolution] = Field(
        default=None, description="The resolution of the output video."
    )
