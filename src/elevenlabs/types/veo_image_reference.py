from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .image_reference import ImageReference, ImageReference_adapter
from .generation_reference import GenerationReference
from .static_asset_reference import StaticAssetReference
from .inline_image_reference import InlineImageReference

VeoImageReferenceRole = typing.Union[typing.Literal["subject", "style"], typing.Any]


class VeoImageReference(BaseModel):
    """A reference image guiding a Veo generation, with its role.

    :param image: image
    :type image: ImageReference
    :param role: How the model uses the image: `subject` places its subject or scene elements into the video; `style` transfers its visual style.
    :type role: VeoImageReferenceRole
    """

    image: ImageReference
    role: VeoImageReferenceRole = Field(
        description="How the model uses the image: `subject` places its subject or scene elements into the video; `style` transfers its visual style."
    )
