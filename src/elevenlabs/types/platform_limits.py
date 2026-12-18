from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .stored_usage_platform_limit import StoredUsagePlatformLimit
from .computed_usage_platform_limit import ComputedUsagePlatformLimit


class PlatformLimits(BaseModel):
    """Unified container for all platform limits. Can be used by: - Billing groups (WorkspaceGroupDBModel.platform_limits) - Child workspaces (SubscriptionDBModel.platform_limits) - API keys (XiApiKeyMetadataDBModel.platform_limits) All fields are required when platform_limits exists. Use limit=None for unlimited.

    :param credits: Platform limit with usage stored in Firestore. Example: credit usage tracked in Firestore., defaults to None
    :type credits: StoredUsagePlatformLimit, optional
    :param pvc: Platform limit with usage computed externally. Example: PVCs use the count_owned_pro_voices_in_billing_group function to compute the usage., defaults to None
    :type pvc: ComputedUsagePlatformLimit, optional
    :param concurrency: Platform limit with usage computed externally. Example: PVCs use the count_owned_pro_voices_in_billing_group function to compute the usage., defaults to None
    :type concurrency: ComputedUsagePlatformLimit, optional
    :param dubbing_concurrency: Platform limit with usage computed externally. Example: PVCs use the count_owned_pro_voices_in_billing_group function to compute the usage., defaults to None
    :type dubbing_concurrency: ComputedUsagePlatformLimit, optional
    :param music_concurrency: Platform limit with usage computed externally. Example: PVCs use the count_owned_pro_voices_in_billing_group function to compute the usage., defaults to None
    :type music_concurrency: ComputedUsagePlatformLimit, optional
    """

    credits: Optional[StoredUsagePlatformLimit] = Field(
        default=None,
        description="Platform limit with usage stored in Firestore. Example: credit usage tracked in Firestore.",
    )
    pvc: Optional[ComputedUsagePlatformLimit] = Field(
        default=None,
        description="Platform limit with usage computed externally. Example: PVCs use the count_owned_pro_voices_in_billing_group function to compute the usage.",
    )
    concurrency: Optional[ComputedUsagePlatformLimit] = Field(
        default=None,
        description="Platform limit with usage computed externally. Example: PVCs use the count_owned_pro_voices_in_billing_group function to compute the usage.",
    )
    dubbing_concurrency: Optional[ComputedUsagePlatformLimit] = Field(
        default=None,
        description="Platform limit with usage computed externally. Example: PVCs use the count_owned_pro_voices_in_billing_group function to compute the usage.",
    )
    music_concurrency: Optional[ComputedUsagePlatformLimit] = Field(
        default=None,
        description="Platform limit with usage computed externally. Example: PVCs use the count_owned_pro_voices_in_billing_group function to compute the usage.",
    )
