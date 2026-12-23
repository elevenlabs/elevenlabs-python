from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .open_ai_audio_input_config_input import OpenAiAudioInputConfigInput
from .open_ai_audio_output_config_input import OpenAiAudioOutputConfigInput


class OpenAiAudioConfigInput(BaseModel):
    """OpenAiAudioConfigInput

    :param input: input, defaults to None
    :type input: OpenAiAudioInputConfigInput, optional
    :param output: output, defaults to None
    :type output: OpenAiAudioOutputConfigInput, optional
    """

    input: Optional[OpenAiAudioInputConfigInput] = Field(default=None)
    output: Optional[OpenAiAudioOutputConfigInput] = Field(default=None)
