from __future__ import annotations
from enum import Enum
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
from .veo_image_reference import VeoImageReference


class Veo31FastRequestDurationSecs(int, Enum):
    """An enumeration representing different categories.

    :cvar _4: 4
    :vartype _4: int
    :cvar _6: 6
    :vartype _6: int
    :cvar _8: 8
    :vartype _8: int
    """

    _4 = 4
    _6 = 6
    _8 = 8

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(lambda x: x.value, Veo31FastRequestDurationSecs._member_map_.values())
        )


Veo31FastRequestAspectRatio = typing.Union[typing.Literal["16:9", "9:16"], typing.Any]

Veo31FastRequestResolution = typing.Union[
    typing.Literal["720p", "1080p", "4K"], typing.Any
]

Veo31FastRequestModelId = typing.Union[
    typing.Literal["veo-3.1-fast-generate-001"], typing.Any
]


class Veo31FastRequest(BaseModel):
    """Request body for the Google Veo 3.1 Fast video model.

    :param webhook: Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint., defaults to None
    :type webhook: WebhookTarget, optional
    :param prompt: A text description of the video to generate.
    :type prompt: str
    :param negative_prompt: A text description of what the video should avoid., defaults to None
    :type negative_prompt: str, optional
    :param seed: A seed for reproducible generation: the same seed and inputs give similar output across generations. Omit for random., defaults to None
    :type seed: int, optional
    :param enhance_prompt: Whether the model may rewrite the prompt to improve results., defaults to None
    :type enhance_prompt: bool, optional
    :param duration_secs: The duration of the output video in seconds., defaults to None
    :type duration_secs: Veo31FastRequestDurationSecs, optional
    :param aspect_ratio: The aspect ratio of the output video., defaults to None
    :type aspect_ratio: Veo31FastRequestAspectRatio, optional
    :param resolution: The resolution of the output video., defaults to None
    :type resolution: Veo31FastRequestResolution, optional
    :param generate_audio: Whether to generate audio with the video., defaults to None
    :type generate_audio: bool, optional
    :param start_frame: The image to use as the video's first frame., defaults to None
    :type start_frame: ImageReference, optional
    :param end_frame: The image to use as the video's last frame., defaults to None
    :type end_frame: ImageReference, optional
    :param images: Up to 3 reference images to draw subjects or style from. Cannot be combined with `start_frame`/`end_frame`, and requires the 8-second duration., defaults to None
    :type images: List[VeoImageReference], optional
    :param model_id: The model to use for the generation.
    :type model_id: Veo31FastRequestModelId
    """

    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint.",
    )
    prompt: str = Field(description="A text description of the video to generate.")
    negative_prompt: Optional[str] = Field(
        default=None, description="A text description of what the video should avoid."
    )
    seed: Optional[int] = Field(
        default=None,
        description="A seed for reproducible generation: the same seed and inputs give similar output across generations. Omit for random.",
    )
    enhance_prompt: Optional[bool] = Field(
        default=None,
        description="Whether the model may rewrite the prompt to improve results.",
    )
    duration_secs: Optional[Veo31FastRequestDurationSecs] = Field(
        default=None, description="The duration of the output video in seconds."
    )
    aspect_ratio: Optional[Veo31FastRequestAspectRatio] = Field(
        default=None, description="The aspect ratio of the output video."
    )
    resolution: Optional[Veo31FastRequestResolution] = Field(
        default=None, description="The resolution of the output video."
    )
    generate_audio: Optional[bool] = Field(
        default=None, description="Whether to generate audio with the video."
    )
    start_frame: Optional[ImageReference] = Field(
        default=None, description="The image to use as the video's first frame."
    )
    end_frame: Optional[ImageReference] = Field(
        default=None, description="The image to use as the video's last frame."
    )
    images: Optional[List[VeoImageReference]] = Field(
        default=None,
        description="Up to 3 reference images to draw subjects or style from. Cannot be combined with `start_frame`/`end_frame`, and requires the 8-second duration.",
    )
    model_id: Veo31FastRequestModelId = Field(
        default="veo-3.1-fast-generate-001",
        description="The model to use for the generation.",
    )
