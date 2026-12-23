from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .reseller_workspace_subscription import ResellerWorkspaceSubscription
from .team_invite_result import TeamInviteResult


class ProvisionResellerWorkspaceResponse(BaseModel):
    """ProvisionResellerWorkspaceResponse

    :param workspace_id: workspace_id
    :type workspace_id: str
    :param business_name: business_name
    :type business_name: str
    :param metadata: Your own key-value pairs for the workspace., defaults to None
    :type metadata: Dict[str, str], optional
    :param billing_tier: billing_tier
    :type billing_tier: str
    :param receptionist_count: receptionist_count
    :type receptionist_count: int
    :param calls_last_30_days: calls_last_30_days
    :type calls_last_30_days: int
    :param created_at_unix: created_at_unix
    :type created_at_unix: int
    :param subscription: The reseller-managed subscription, when this workspace has one. None means the reseller sells nothing here: no tier is assigned yet, or the workspace pays for its own subscription (see charge_customer)., defaults to None
    :type subscription: ResellerWorkspaceSubscription, optional
    :param charge_customer: The workspace pays for its own subscription, so its tier can't be assigned or changed here., defaults to None
    :type charge_customer: bool, optional
    :param can_delete: Whether this workspace can be soft-deleted. Standard billing requires it to have no paid plan or ongoing Stripe subscription., defaults to None
    :type can_delete: bool, optional
    :param has_payment_issue: A charge for this workspace is unpaid. Assigning or changing a tier is refused until it clears, so surface it rather than letting it fail., defaults to None
    :type has_payment_issue: bool, optional
    :param owner_email: The customer's main contact: the email of the workspace's earliest admin that is a person. None until someone invited as admin joins., defaults to None
    :type owner_email: str, optional
    :param onboarding_completed_at_unix: When onboarding finished. Until then the onboarding wizard may replace or remove the workspace's business data., defaults to None
    :type onboarding_completed_at_unix: int, optional
    :param member_results: member_results, defaults to None
    :type member_results: List[TeamInviteResult], optional
    """

    workspace_id: str
    business_name: str
    metadata: Optional[Dict[str, str]] = Field(
        default=None, description="Your own key-value pairs for the workspace."
    )
    billing_tier: Optional[str]
    receptionist_count: int
    calls_last_30_days: int
    created_at_unix: int
    subscription: Optional[ResellerWorkspaceSubscription] = Field(
        default=None,
        description="The reseller-managed subscription, when this workspace has one. None means the reseller sells nothing here: no tier is assigned yet, or the workspace pays for its own subscription (see charge_customer).",
    )
    charge_customer: Optional[bool] = Field(
        default=None,
        description="The workspace pays for its own subscription, so its tier can't be assigned or changed here.",
    )
    can_delete: Optional[bool] = Field(
        default=None,
        description="Whether this workspace can be soft-deleted. Standard billing requires it to have no paid plan or ongoing Stripe subscription.",
    )
    has_payment_issue: Optional[bool] = Field(
        default=None,
        description="A charge for this workspace is unpaid. Assigning or changing a tier is refused until it clears, so surface it rather than letting it fail.",
    )
    owner_email: Optional[str] = Field(
        default=None,
        description="The customer's main contact: the email of the workspace's earliest admin that is a person. None until someone invited as admin joins.",
    )
    onboarding_completed_at_unix: Optional[int] = Field(
        default=None,
        description="When onboarding finished. Until then the onboarding wizard may replace or remove the workspace's business data.",
    )
    member_results: Optional[List[TeamInviteResult]] = Field(default=None)
