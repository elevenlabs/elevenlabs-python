from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .open_ai_audio_input_config_output import OpenAiAudioInputConfigOutput
from .open_ai_audio_output_config_output import OpenAiAudioOutputConfigOutput


class OpenAiAudioConfigOutput(BaseModel):
    """OpenAiAudioConfigOutput

    :param input: input, defaults to None
    :type input: OpenAiAudioInputConfigOutput, optional
    :param output: output, defaults to None
    :type output: OpenAiAudioOutputConfigOutput, optional
    """

    input: Optional[OpenAiAudioInputConfigOutput] = Field(default=None)
    output: Optional[OpenAiAudioOutputConfigOutput] = Field(default=None)
