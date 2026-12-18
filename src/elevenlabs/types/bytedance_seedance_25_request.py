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
from .video_reference import VideoReference, VideoReference_adapter
from .inline_video_reference import InlineVideoReference
from .audio_reference import AudioReference, AudioReference_adapter
from .inline_audio_reference import InlineAudioReference

BytedanceSeedance25RequestModelId = typing.Union[
    typing.Literal["bytedance-seedance-v2.5"], typing.Any
]

BytedanceSeedance25RequestAspectRatio = typing.Union[
    typing.Literal["auto", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"], typing.Any
]

BytedanceSeedance25RequestResolution = typing.Union[
    typing.Literal["480p", "720p", "1080p", "4k"], typing.Any
]


class BytedanceSeedance25Request(BaseModel):
    """Request body for the ByteDance Seedance 2.5 video model. Diverges from the Seedance 2.0 public shape: durations up to 30s, larger reference caps, audio-only input allowed, and no ``seed`` (Ark tolerates it but does not honour it). ByteDance models are disabled by default and require explicit approval before use. Contact support to request access.

    :param webhook: Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint., defaults to None
    :type webhook: WebhookTarget, optional
    :param model_id: The model to use for the generation.
    :type model_id: BytedanceSeedance25RequestModelId
    :param prompt: A text description of the video to generate.
    :type prompt: str
    :param aspect_ratio: The aspect ratio of the output video. With `auto`, the model picks an aspect ratio based on the inputs. First-frame / first-and-last-frame tasks always use `auto`., defaults to None
    :type aspect_ratio: BytedanceSeedance25RequestAspectRatio, optional
    :param resolution: The resolution of the output video., defaults to None
    :type resolution: BytedanceSeedance25RequestResolution, optional
    :param duration_secs: The duration of the output video in seconds., defaults to None
    :type duration_secs: int, optional
    :param generate_audio: Whether to generate audio with the video., defaults to None
    :type generate_audio: bool, optional
    :param start_frame: The image to use as the video's first frame., defaults to None
    :type start_frame: ImageReference, optional
    :param end_frame: The image to use as the video's last frame., defaults to None
    :type end_frame: ImageReference, optional
    :param images: Up to 30 reference images to draw subjects from. Cannot be combined with `start_frame`/`end_frame`., defaults to None
    :type images: List[ImageReference], optional
    :param videos: Up to 10 reference videos to draw subjects or motion from. Cannot be combined with `start_frame`/`end_frame`., defaults to None
    :type videos: List[VideoReference], optional
    :param audios: Up to 10 reference audios, e.g. for lipsync. Cannot be combined with `start_frame`/`end_frame`., defaults to None
    :type audios: List[AudioReference], optional
    """

    webhook: Optional[WebhookTarget] = Field(
        default=None,
        description="Include to send the generation's result to the workspace's configured flows webhooks once it completes or fails. The webhook payload matches the terminal response of the corresponding GET endpoint.",
    )
    model_id: BytedanceSeedance25RequestModelId = Field(
        default="bytedance-seedance-v2.5",
        description="The model to use for the generation.",
    )
    prompt: str = Field(description="A text description of the video to generate.")
    aspect_ratio: Optional[BytedanceSeedance25RequestAspectRatio] = Field(
        default=None,
        description="The aspect ratio of the output video. With `auto`, the model picks an aspect ratio based on the inputs. First-frame / first-and-last-frame tasks always use `auto`.",
    )
    resolution: Optional[BytedanceSeedance25RequestResolution] = Field(
        default=None, description="The resolution of the output video."
    )
    duration_secs: Optional[int] = Field(
        default=None, description="The duration of the output video in seconds."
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
    images: Optional[List[ImageReference]] = Field(
        default=None,
        description="Up to 30 reference images to draw subjects from. Cannot be combined with `start_frame`/`end_frame`.",
    )
    videos: Optional[List[VideoReference]] = Field(
        default=None,
        description="Up to 10 reference videos to draw subjects or motion from. Cannot be combined with `start_frame`/`end_frame`.",
    )
    audios: Optional[List[AudioReference]] = Field(
        default=None,
        description="Up to 10 reference audios, e.g. for lipsync. Cannot be combined with `start_frame`/`end_frame`.",
    )
