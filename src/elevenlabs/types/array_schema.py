from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import TYPE_CHECKING
from .utils.base_model import BaseModel
from .string_schema import StringSchema
from .number_schema import NumberSchema
from .integer_schema import IntegerSchema
from .boolean_schema import BooleanSchema
from .image_schema import ImageSchema
from .video_schema import VideoSchema
from .audio_schema import AudioSchema
from .voice_schema import VoiceSchema

if TYPE_CHECKING:
    from .content_schema import ContentSchema, ContentSchema_adapter
    from .object_schema import ObjectSchema

ArraySchemaType = typing.Union[typing.Literal["array"], typing.Any]


class ArraySchema(BaseModel):
    """ArraySchema

    :param title: title, defaults to None
    :type title: str, optional
    :param description: description, defaults to None
    :type description: str, optional
    :param type: type, defaults to None
    :type type: ArraySchemaType, optional
    :param items: items
    :type items: ContentSchema
    """

    title: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)
    type: Optional[ArraySchemaType] = Field(default=None)
    items: ContentSchema


# Note: This model has circular dependencies with: content_schema
# Forward references will be resolved when model_rebuild() is called from models/__init__.py


from . import _complete_models

_complete_models(ArraySchema)
