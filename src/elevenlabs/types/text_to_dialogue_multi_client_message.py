from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class TextToDialogueMultiClientMessageInputsItem(BaseModel):
    """TextToDialogueMultiClientMessageInputsItem

    :param text: Text to convert to speech.
    :type text: str
    :param voice_id: Voice ID for this segment.
    :type voice_id: str
    :param new_turn: Signal that this input starts a new speaker turn for prosody continuity., defaults to None
    :type new_turn: bool, optional
    """

    text: str = Field(description="Text to convert to speech.")
    voice_id: str = Field(description="Voice ID for this segment.")
    new_turn: Optional[bool] = Field(
        default=None,
        description="Signal that this input starts a new speaker turn for prosody continuity.",
    )


class TextToDialogueMultiClientMessageVoiceSettings(BaseModel):
    """Voice settings for the connection.

    :param stability: Determines how stable the voice is and the randomness between each generation. Lower values introduce broader emotional range for the voice. Higher values can result in a monotonous voice with limited emotion., defaults to None
    :type stability: float, optional
    :param similarity: Determines how strongly the model is guided while generating. Higher values make the model adhere more closely to the voice, at the cost of variation. Not supported by every model., defaults to None
    :type similarity: float, optional
    :param clone_strength: Controls how closely the output matches your professional voice clone samples (0–1). Lower values sound more versatile, while higher values preserve more of the original voice characteristics. We recommend 0 for most use cases, but if you do run into issues 0.5 could be a good fallback. Applies only to professional voice clones fine-tuned for the selected v4 model., defaults to None
    :type clone_strength: float, optional
    """

    stability: Optional[float] = Field(
        default=None,
        description="Determines how stable the voice is and the randomness between each generation. Lower values introduce broader emotional range for the voice. Higher values can result in a monotonous voice with limited emotion.",
    )
    similarity: Optional[float] = Field(
        default=None,
        description="Determines how strongly the model is guided while generating. Higher values make the model adhere more closely to the voice, at the cost of variation. Not supported by every model.",
    )
    clone_strength: Optional[float] = Field(
        default=None,
        description="Controls how closely the output matches your professional voice clone samples (0–1). Lower values sound more versatile, while higher values preserve more of the original voice characteristics. We recommend 0 for most use cases, but if you do run into issues 0.5 could be a good fallback. Applies only to professional voice clones fine-tuned for the selected v4 model.",
    )


class TextToDialogueMultiClientMessagePronunciationDictionaryLocatorsItem(BaseModel):
    """A locator for other documents to be able to reference a specific dictionary and it's version. This is a pydantic version of PronunciationDictionaryVersionLocatorDBModel. Required to ensure compat with the rest of the agent data models.

    :param pronunciation_dictionary_id: The ID of the pronunciation dictionary
    :type pronunciation_dictionary_id: str
    :param version_id: The ID of the version of the pronunciation dictionary
    :type version_id: str
    """

    pronunciation_dictionary_id: str = Field(
        description="The ID of the pronunciation dictionary"
    )
    version_id: str = Field(
        description="The ID of the version of the pronunciation dictionary"
    )


class TextToDialogueMultiClientMessage(BaseModel):
    """Client -> server message for the multi-context endpoint. Adds a ``context_id`` so several independent dialogue streams can be multiplexed over a single socket. ``voices``/``voice_settings``/ ``pronunciation_dictionary_locators`` apply to a context's first message (not the connection).

    :param inputs: inputs, defaults to None
    :type inputs: List[TextToDialogueMultiClientMessageInputsItem], optional
    :param flush: flush, defaults to None
    :type flush: bool, optional
    :param close_socket: close_socket, defaults to None
    :type close_socket: bool, optional
    :param keep_alive: keep_alive, defaults to None
    :type keep_alive: bool, optional
    :param xi_api_key: xi_api_key, defaults to None
    :type xi_api_key: str, optional
    :param authorization: authorization, defaults to None
    :type authorization: str, optional
    :param single_use_token: single_use_token, defaults to None
    :type single_use_token: str, optional
    :param voices: List of voice IDs to register for the connection., defaults to None
    :type voices: List[str], optional
    :param voice_settings: Voice settings for the connection., defaults to None
    :type voice_settings: TextToDialogueMultiClientMessageVoiceSettings, optional
    :param pronunciation_dictionary_locators: pronunciation_dictionary_locators, defaults to None
    :type pronunciation_dictionary_locators: List[TextToDialogueMultiClientMessagePronunciationDictionaryLocatorsItem], optional
    :param context_id: Context ID for an independent dialogue stream within the socket., defaults to None
    :type context_id: str, optional
    :param close_context: Flush and close this context, leaving other contexts open., defaults to None
    :type close_context: bool, optional
    """

    inputs: Optional[List[TextToDialogueMultiClientMessageInputsItem]] = Field(
        default=None
    )
    flush: Optional[bool] = Field(default=None)
    close_socket: Optional[bool] = Field(default=None)
    keep_alive: Optional[bool] = Field(default=None)
    xi_api_key: Optional[str] = Field(default=None)
    authorization: Optional[str] = Field(default=None)
    single_use_token: Optional[str] = Field(default=None)
    voices: Optional[List[str]] = Field(
        default=None, description="List of voice IDs to register for the connection."
    )
    voice_settings: Optional[TextToDialogueMultiClientMessageVoiceSettings] = Field(
        default=None, description="Voice settings for the connection."
    )
    pronunciation_dictionary_locators: Optional[
        List[TextToDialogueMultiClientMessagePronunciationDictionaryLocatorsItem]
    ] = Field(default=None)
    context_id: Optional[str] = Field(
        default=None,
        description="Context ID for an independent dialogue stream within the socket.",
    )
    close_context: Optional[bool] = Field(
        default=None,
        description="Flush and close this context, leaving other contexts open.",
    )
