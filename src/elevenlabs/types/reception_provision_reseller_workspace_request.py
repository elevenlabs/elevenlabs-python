from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .reception_vertical import ReceptionVertical
from .provision_reseller_workspace_subscription import (
    ProvisionResellerWorkspaceSubscription,
)
from .team_invite_request import TeamInviteRequest


class ReceptionProvisionResellerWorkspaceRequest(BaseModel):
    """ReceptionProvisionResellerWorkspaceRequest

    :param business_name: business_name
    :type business_name: str
    :param vertical: The business's vertical, used with `complete_onboarding`. Without it, onboarding picks the vertical as usual., defaults to None
    :type vertical: ReceptionVertical, optional
    :param business_country: The country the business starts in, as a two-letter ISO 3166-1 code (`GB` for the United Kingdom, not `UK`). For a country Reception has a language for, the receptionist starts in its most common one unless `language` is given, and the business's own prices use the country's currency. A `phone_number` has to be from this country. The owner can change it in sign-up., defaults to None
    :type business_country: str, optional
    :param language: The language the receptionist starts in, as one of Reception's language codes, such as `fr`, or `pt-br` for Brazilian Portuguese; not a locale like `fr-CA` or a name like `French`. Needs `business_country`. A language set by your default template takes precedence., defaults to None
    :type language: str, optional
    :param template_id: The template the receptionist starts from, used with `complete_onboarding`. It must be one businesses can choose, for the business's vertical or `other`. Without it, the receptionist starts from your default for the vertical., defaults to None
    :type template_id: str, optional
    :param charge_customer: Bill the workspace's own customer instead of the reseller: it checks out and sees its billing itself, and the reseller earns a commission. Only for a reseller on standard billing., defaults to None
    :type charge_customer: bool, optional
    :param subscription: Paid tier to subscribe to. Omitted leaves the workspace with no subscription., defaults to None
    :type subscription: ProvisionResellerWorkspaceSubscription, optional
    :param phone_number: A free number from the reseller's phone pool, reserved for the workspace until onboarding binds it to the receptionist., defaults to None
    :type phone_number: str, optional
    :param members: People to invite once the workspace exists, capped by the tier's team size. Best-effort: each outcome is in `member_results`., defaults to None
    :type members: List[TeamInviteRequest], optional
    :param complete_onboarding: Finish setup right away, as `POST /v1/reception/reseller/workspaces/{workspace_id}/complete-onboarding` does. Best-effort: `onboarding_completed_at_unix` stays null on failure, and that call can be retried., defaults to None
    :type complete_onboarding: bool, optional
    :param metadata: Your own key-value pairs for the workspace, such as your customer or contract id. Up to 20 keys of up to 40 characters, without `.` or `$`, and values of up to 500 characters. Not shown to the workspace's members., defaults to None
    :type metadata: Dict[str, str], optional
    :param idempotency_key: Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key., defaults to None
    :type idempotency_key: str, optional
    """

    business_name: str
    vertical: Optional[ReceptionVertical] = Field(
        default=None,
        description="The business's vertical, used with `complete_onboarding`. Without it, onboarding picks the vertical as usual.",
    )
    business_country: Optional[str] = Field(
        default=None,
        description="The country the business starts in, as a two-letter ISO 3166-1 code (`GB` for the United Kingdom, not `UK`). For a country Reception has a language for, the receptionist starts in its most common one unless `language` is given, and the business's own prices use the country's currency. A `phone_number` has to be from this country. The owner can change it in sign-up.",
    )
    language: Optional[str] = Field(
        default=None,
        description="The language the receptionist starts in, as one of Reception's language codes, such as `fr`, or `pt-br` for Brazilian Portuguese; not a locale like `fr-CA` or a name like `French`. Needs `business_country`. A language set by your default template takes precedence.",
    )
    template_id: Optional[str] = Field(
        default=None,
        description="The template the receptionist starts from, used with `complete_onboarding`. It must be one businesses can choose, for the business's vertical or `other`. Without it, the receptionist starts from your default for the vertical.",
    )
    charge_customer: Optional[bool] = Field(
        default=None,
        description="Bill the workspace's own customer instead of the reseller: it checks out and sees its billing itself, and the reseller earns a commission. Only for a reseller on standard billing.",
    )
    subscription: Optional[ProvisionResellerWorkspaceSubscription] = Field(
        default=None,
        description="Paid tier to subscribe to. Omitted leaves the workspace with no subscription.",
    )
    phone_number: Optional[str] = Field(
        default=None,
        description="A free number from the reseller's phone pool, reserved for the workspace until onboarding binds it to the receptionist.",
    )
    members: Optional[List[TeamInviteRequest]] = Field(
        default=None,
        description="People to invite once the workspace exists, capped by the tier's team size. Best-effort: each outcome is in `member_results`.",
    )
    complete_onboarding: Optional[bool] = Field(
        default=None,
        description="Finish setup right away, as `POST /v1/reception/reseller/workspaces/{workspace_id}/complete-onboarding` does. Best-effort: `onboarding_completed_at_unix` stays null on failure, and that call can be retried.",
    )
    metadata: Optional[Dict[str, str]] = Field(
        default=None,
        description="Your own key-value pairs for the workspace, such as your customer or contract id. Up to 20 keys of up to 40 characters, without `.` or `$`, and values of up to 500 characters. Not shown to the workspace's members.",
    )
    idempotency_key: Optional[str] = Field(
        default=None,
        description="Client-generated key that makes a retry safe. The same key and body within 24 hours returns the first result without running again. While that first request is still running, a retry gets 409 `idempotency_key_in_progress`; a different body with the same key gets 400 `idempotency_key_reused`. A request that fails is not saved, so it can be retried with the same key.",
    )
