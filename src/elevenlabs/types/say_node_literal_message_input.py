from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .translated_string import TranslatedString

SayNodeLiteralMessageInputType = typing.Union[typing.Literal["literal"], typing.Any]


class SayNodeLiteralMessageInput(BaseModel):
    """SayNodeLiteralMessageInput

    :param type: type, defaults to None
    :type type: SayNodeLiteralMessageInputType, optional
    :param text: Exact text spoken by the agent. Supports `{{variable_name}}` dynamic variable placeholders.
    :type text: str
    :param text_translations: Translations of `text`, keyed by language code. When the conversation language has an entry, its value is spoken instead of `text`., defaults to None
    :type text_translations: Dict[str, TranslatedString], optional
    """

    type: Optional[SayNodeLiteralMessageInputType] = Field(default=None)
    text: str = Field(
        description="Exact text spoken by the agent. Supports `{{variable_name}}` dynamic variable placeholders."
    )
    text_translations: Optional[Dict[str, TranslatedString]] = Field(
        default=None,
        description="Translations of `text`, keyed by language code. When the conversation language has an entry, its value is spoken instead of `text`.",
    )
