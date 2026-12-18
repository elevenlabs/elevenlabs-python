from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MultimodalMessageType = typing.Union[typing.Literal["multimodal_message"], typing.Any]

UserMessageInputItemType = typing.Union[typing.Literal["user_message"], typing.Any]

MultimodalMessageTextSourceMedium = typing.Union[
    typing.Literal["audio", "dtmf", "text", "image", "file"], typing.Any
]


class MultimodalMessageText(BaseModel):
    """MultimodalMessageText

    :param id: id, defaults to None
    :type id: str, optional
    :param type: type, defaults to None
    :type type: UserMessageInputItemType, optional
    :param text: text, defaults to None
    :type text: str, optional
    :param user_identifier: user_identifier, defaults to None
    :type user_identifier: str, optional
    :param source_medium: source_medium, defaults to None
    :type source_medium: MultimodalMessageTextSourceMedium, optional
    """

    id: Optional[str] = Field(default=None)
    type: Optional[UserMessageInputItemType] = Field(default=None)
    text: Optional[str] = Field(default=None)
    user_identifier: Optional[str] = Field(default=None)
    source_medium: Optional[MultimodalMessageTextSourceMedium] = Field(default=None)


MultimodalMessageFileType = typing.Union[typing.Literal["file_input"], typing.Any]


class MultimodalMessageFile(BaseModel):
    """Deprecated: single attachment, kept for clients that predate `files`. Ignored when `files` is set.

    :param type: type, defaults to None
    :type type: MultimodalMessageFileType, optional
    :param file_id: file_id
    :type file_id: str
    """

    type: Optional[MultimodalMessageFileType] = Field(default=None)
    file_id: str


MultimodalMessageFilesItemType = typing.Union[typing.Literal["file_input"], typing.Any]


class MultimodalMessageFilesItem(BaseModel):
    """MultimodalMessageFilesItem

    :param type: type, defaults to None
    :type type: MultimodalMessageFilesItemType, optional
    :param file_id: file_id
    :type file_id: str
    """

    type: Optional[MultimodalMessageFilesItemType] = Field(default=None)
    file_id: str


class MultimodalMessage(BaseModel):
    """MultimodalMessage

    :param type: type, defaults to None
    :type type: MultimodalMessageType, optional
    :param text: text, defaults to None
    :type text: MultimodalMessageText, optional
    :param file: Deprecated: single attachment, kept for clients that predate `files`. Ignored when `files` is set., defaults to None
    :type file: MultimodalMessageFile, optional
    :param files: Files attached to this message, at most 5. Each file must already have been uploaded via the conversation file upload endpoint., defaults to None
    :type files: List[MultimodalMessageFilesItem], optional
    """

    type: Optional[MultimodalMessageType] = Field(default=None)
    text: Optional[MultimodalMessageText] = Field(default=None)
    file: Optional[MultimodalMessageFile] = Field(
        default=None,
        description="Deprecated: single attachment, kept for clients that predate `files`. Ignored when `files` is set.",
    )
    files: Optional[List[MultimodalMessageFilesItem]] = Field(
        default=None,
        description="Files attached to this message, at most 5. Each file must already have been uploaded via the conversation file upload endpoint.",
    )
