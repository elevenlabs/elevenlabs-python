from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import TYPE_CHECKING
from typing import Literal
from pydantic import Field
from .string_schema import StringSchema
from .number_schema import NumberSchema
from .integer_schema import IntegerSchema
from .boolean_schema import BooleanSchema
from .image_schema import ImageSchema
from .video_schema import VideoSchema
from .audio_schema import AudioSchema
from .voice_schema import VoiceSchema
from .object_schema import ObjectSchema
from .array_schema import ArraySchema


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_String(StringSchema):
    type: Literal["string"] = Field(default="string")


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_Number(NumberSchema):
    type: Literal["number"] = Field(default="number")


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_Integer(IntegerSchema):
    type: Literal["integer"] = Field(default="integer")


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_Boolean(BooleanSchema):
    type: Literal["boolean"] = Field(default="boolean")


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_Image(ImageSchema):
    type: Literal["image"] = Field(default="image")


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_Video(VideoSchema):
    type: Literal["video"] = Field(default="video")


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_Audio(AudioSchema):
    type: Literal["audio"] = Field(default="audio")


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_Voice(VoiceSchema):
    type: Literal["voice"] = Field(default="voice")


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_Object(ObjectSchema):
    type: Literal["object"] = Field(default="object")


# fernMode variant type for a shared-component member of ContentSchema
class ContentSchema_Array(ArraySchema):
    type: Literal["array"] = Field(default="array")


# Union type for ContentSchema
# Pydantic selects the member by the value of its "type" field
ContentSchema = Annotated[
    Union[
        ContentSchema_String,
        ContentSchema_Number,
        ContentSchema_Integer,
        ContentSchema_Boolean,
        ContentSchema_Image,
        ContentSchema_Video,
        ContentSchema_Audio,
        ContentSchema_Voice,
        ContentSchema_Object,
        ContentSchema_Array,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ContentSchema
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ContentSchema_adapter: TypeAdapter[Any] = TypeAdapter(ContentSchema)


from . import _complete_models

_complete_models(
    ContentSchema_String,
    ContentSchema_Number,
    ContentSchema_Integer,
    ContentSchema_Boolean,
    ContentSchema_Image,
    ContentSchema_Video,
    ContentSchema_Audio,
    ContentSchema_Voice,
    ContentSchema_Object,
    ContentSchema_Array,
)
