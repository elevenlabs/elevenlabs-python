from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .library_voice_match_response_model import LibraryVoiceMatchResponseModel


class AddVoiceIvcResponseModel(BaseModel):
    """AddVoiceIvcResponseModel

    :param voice_id: The ID of the newly created voice.
    :type voice_id: str
    :param requires_verification: Whether the voice requires verification
    :type requires_verification: bool
    :param library_voice_match: Set when the samples match a protected voice that is available in the Voice Library. The new voice requires verification before use; adding the library voice is the alternative., defaults to None
    :type library_voice_match: LibraryVoiceMatchResponseModel, optional
    """

    voice_id: str = Field(description="The ID of the newly created voice.")
    requires_verification: bool = Field(
        description="Whether the voice requires verification"
    )
    library_voice_match: Optional[LibraryVoiceMatchResponseModel] = Field(
        default=None,
        description="Set when the samples match a protected voice that is available in the Voice Library. The new voice requires verification before use; adding the library voice is the alternative.",
    )
