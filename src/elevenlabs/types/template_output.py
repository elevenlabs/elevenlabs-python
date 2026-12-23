from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import TYPE_CHECKING
from typing import Literal
from pydantic import Field
from .template_image_output import TemplateImageOutput
from .template_video_output import TemplateVideoOutput
from .template_audio_output import TemplateAudioOutput
from .template_string_output import TemplateStringOutput
from .template_integer_output import TemplateIntegerOutput
from .template_number_output import TemplateNumberOutput
from .template_boolean_output import TemplateBooleanOutput
from .template_array_output import TemplateArrayOutput
from .template_object_output import TemplateObjectOutput


# fernMode variant type for a shared-component member of TemplateOutput
class TemplateOutput_Image(TemplateImageOutput):
    type: Literal["image"] = Field(
        default="image",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )


# fernMode variant type for a shared-component member of TemplateOutput
class TemplateOutput_Video(TemplateVideoOutput):
    type: Literal["video"] = Field(
        default="video",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )


# fernMode variant type for a shared-component member of TemplateOutput
class TemplateOutput_Audio(TemplateAudioOutput):
    type: Literal["audio"] = Field(
        default="audio",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )


# fernMode variant type for a shared-component member of TemplateOutput
class TemplateOutput_String(TemplateStringOutput):
    type: Literal["string"] = Field(
        default="string",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )


# fernMode variant type for a shared-component member of TemplateOutput
class TemplateOutput_Integer(TemplateIntegerOutput):
    type: Literal["integer"] = Field(
        default="integer",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )


# fernMode variant type for a shared-component member of TemplateOutput
class TemplateOutput_Number(TemplateNumberOutput):
    type: Literal["number"] = Field(
        default="number",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )


# fernMode variant type for a shared-component member of TemplateOutput
class TemplateOutput_Boolean(TemplateBooleanOutput):
    type: Literal["boolean"] = Field(
        default="boolean",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )


# fernMode variant type for a shared-component member of TemplateOutput
class TemplateOutput_Array(TemplateArrayOutput):
    type: Literal["array"] = Field(
        default="array",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )


# fernMode variant type for a shared-component member of TemplateOutput
class TemplateOutput_Object(TemplateObjectOutput):
    type: Literal["object"] = Field(
        default="object",
        description="The kind of output: the `type` of the port's `content_schema`.",
    )


# Union type for TemplateOutput
# Pydantic selects the member by the value of its "type" field
TemplateOutput = Annotated[
    Union[
        TemplateOutput_Image,
        TemplateOutput_Video,
        TemplateOutput_Audio,
        TemplateOutput_String,
        TemplateOutput_Integer,
        TemplateOutput_Number,
        TemplateOutput_Boolean,
        TemplateOutput_Array,
        TemplateOutput_Object,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TemplateOutput
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TemplateOutput_adapter: TypeAdapter[Any] = TypeAdapter(TemplateOutput)


from . import _complete_models

_complete_models(
    TemplateOutput_Image,
    TemplateOutput_Video,
    TemplateOutput_Audio,
    TemplateOutput_String,
    TemplateOutput_Integer,
    TemplateOutput_Number,
    TemplateOutput_Boolean,
    TemplateOutput_Array,
    TemplateOutput_Object,
)
