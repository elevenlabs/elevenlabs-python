from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import TYPE_CHECKING
from typing import Dict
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
    from .array_schema import ArraySchema

ObjectSchemaType = typing.Union[typing.Literal["object"], typing.Any]


class ObjectSchema(BaseModel):
    """ObjectSchema

    :param title: title, defaults to None
    :type title: str, optional
    :param description: description, defaults to None
    :type description: str, optional
    :param type: type, defaults to None
    :type type: ObjectSchemaType, optional
    :param properties: properties, defaults to None
    :type properties: Dict[str, ContentSchema], optional
    :param required: required, defaults to None
    :type required: List[str], optional
    """

    title: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)
    type: Optional[ObjectSchemaType] = Field(default=None)
    properties: Optional[Dict[str, ContentSchema]] = Field(default=None)
    required: Optional[List[str]] = Field(default=None)


# Note: This model has circular dependencies with: content_schema
# Forward references will be resolved when model_rebuild() is called from models/__init__.py


from . import _complete_models

_complete_models(ObjectSchema)
