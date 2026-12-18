from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .translated_string import TranslatedString

SayNodeLiteralMessageOutputType = typing.Union[typing.Literal["literal"], typing.Any]


class SayNodeLiteralMessageOutput(BaseModel):
    """SayNodeLiteralMessageOutput

    :param type: type
    :type type: SayNodeLiteralMessageOutputType
    :param text: Exact text spoken by the agent. Supports `{{variable_name}}` dynamic variable placeholders.
    :type text: str
    :param text_translations: Translations of `text`, keyed by language code. When the conversation language has an entry, its value is spoken instead of `text`.
    :type text_translations: Dict[str, TranslatedString]
    """

    type: SayNodeLiteralMessageOutputType = Field(default="literal")
    text: str = Field(
        description="Exact text spoken by the agent. Supports `{{variable_name}}` dynamic variable placeholders."
    )
    text_translations: Dict[str, TranslatedString] = Field(
        description="Translations of `text`, keyed by language code. When the conversation language has an entry, its value is spoken instead of `text`."
    )
