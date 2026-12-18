from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .application_number_type import ApplicationNumberType


class CreatePhoneAssignmentRequest(BaseModel):
    """Body for giving a receptionist a phone number.

    :param customer_facing_agent_id: The receptionist that answers calls to the number.
    :type customer_facing_agent_id: str
    :param area_codes: Preferred area codes, e.g. `["415", "628"]`. In the US and Canada, codes outside the business's country are ignored, and any number is given when none of these is available. For a local number in a country that requires paperwork, give the code as dialed in that country, e.g. `["020"]` for London, and only a number in one of the first five of these areas is issued. Ignored where a local number has to be in the business address's own area, or where numbers have no area., defaults to None
    :type area_codes: List[str], optional
    :param number_type: Local or mobile, in a country that requires paperwork before a number takes calls. Leave unset to try mobile first. Ignored in the US and Canada., defaults to None
    :type number_type: ApplicationNumberType, optional
    :param idempotency_key: Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key., defaults to None
    :type idempotency_key: str, optional
    """

    customer_facing_agent_id: str = Field(
        description="The receptionist that answers calls to the number."
    )
    area_codes: Optional[List[str]] = Field(
        default=None,
        description='Preferred area codes, e.g. `["415", "628"]`. In the US and Canada, codes outside the business\'s country are ignored, and any number is given when none of these is available. For a local number in a country that requires paperwork, give the code as dialed in that country, e.g. `["020"]` for London, and only a number in one of the first five of these areas is issued. Ignored where a local number has to be in the business address\'s own area, or where numbers have no area.',
    )
    number_type: Optional[ApplicationNumberType] = Field(
        default=None,
        description="Local or mobile, in a country that requires paperwork before a number takes calls. Leave unset to try mobile first. Ignored in the US and Canada.",
    )
    idempotency_key: Optional[str] = Field(
        default=None,
        description="Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.",
    )
