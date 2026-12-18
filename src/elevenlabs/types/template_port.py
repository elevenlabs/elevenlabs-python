from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .content_schema import ContentSchema, ContentSchema_adapter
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


class TemplatePort(BaseModel):
    """One input or output port of a published template version.

    :param id: The port id. Input ids are the keys of the `inputs` map on `POST /v1/flows/templates/{template_id}/runs`; output ids are the keys of the `outputs` map on the run response.
    :type id: str
    :param content_schema: content_schema
    :type content_schema: ContentSchema
    """

    id: str = Field(
        description="The port id. Input ids are the keys of the `inputs` map on `POST /v1/flows/templates/{template_id}/runs`; output ids are the keys of the `outputs` map on the run response."
    )
    content_schema: ContentSchema
