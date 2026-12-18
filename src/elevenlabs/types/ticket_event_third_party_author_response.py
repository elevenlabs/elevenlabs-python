from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TicketEventThirdPartyAuthorResponseType = typing.Union[
    typing.Literal["third_party"], typing.Any
]


class TicketEventThirdPartyAuthorResponse(BaseModel):
    """TicketEventThirdPartyAuthorResponse

    :param id: id
    :type id: str
    :param first_name: first_name
    :type first_name: str
    :param last_name: last_name
    :type last_name: str
    :param full_name: full_name
    :type full_name: str
    :param email: email
    :type email: str
    :param type: type
    :type type: TicketEventThirdPartyAuthorResponseType
    """

    id: str
    first_name: Optional[str]
    last_name: Optional[str]
    full_name: Optional[str]
    email: Optional[str]
    type: TicketEventThirdPartyAuthorResponseType = Field(default="third_party")
