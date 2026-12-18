from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class LibraryVoiceMatchResponseModel(BaseModel):
    """A Voice Library voice the uploaded audio matched, offered in place of the clone.

    :param library_voice_id: The ID of the matched Voice Library voice.
    :type library_voice_id: str
    :param public_owner_id: The public owner ID of the Voice Library voice. Pass it with library_voice_id to POST /v1/voices/add/{public_user_id}/{voice_id} to add the voice.
    :type public_owner_id: str
    """

    library_voice_id: str = Field(
        description="The ID of the matched Voice Library voice."
    )
    public_owner_id: str = Field(
        description="The public owner ID of the Voice Library voice. Pass it with library_voice_id to POST /v1/voices/add/{public_user_id}/{voice_id} to add the voice."
    )
