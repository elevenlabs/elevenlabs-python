from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .permitted_resource_access_info import PermittedResourceAccessInfo
from .withheld import Withheld

# Union type for PermittedTestInvocationSummaryResponseModelCreditsUsed
# Pydantic will attempt to validate against each type in order
PermittedTestInvocationSummaryResponseModelCreditsUsed = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedTestInvocationSummaryResponseModelCreditsUsed
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTestInvocationSummaryResponseModelCreditsUsed_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTestInvocationSummaryResponseModelCreditsUsed)
)


# Union type for PermittedTestInvocationSummaryResponseModelTotalPrice
# Pydantic will attempt to validate against each type in order
PermittedTestInvocationSummaryResponseModelTotalPrice = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedTestInvocationSummaryResponseModelTotalPrice
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTestInvocationSummaryResponseModelTotalPrice_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTestInvocationSummaryResponseModelTotalPrice)
)


class PermittedTestInvocationSummaryResponseModel(BaseModel):
    """PermittedTestInvocationSummaryResponseModel

    :param id: The ID of the test invocation
    :type id: str
    :param name: The user-provided name of the test invocation, if one was set., defaults to None
    :type name: str, optional
    :param agent_id: The ID of the agent this test invocation belongs to, defaults to None
    :type agent_id: str, optional
    :param branch_id: The ID of the branch this test invocation was run on, defaults to None
    :type branch_id: str, optional
    :param version_id: The ID of the agent version this test invocation ran against. For draft or config-override runs this is the version those uncommitted changes were applied on top of. None only for runs recorded before this field existed., defaults to None
    :type version_id: str, optional
    :param ran_against_draft: Whether the run included uncommitted changes (a saved draft or an ad-hoc config override) layered on top of version_id., defaults to None
    :type ran_against_draft: bool, optional
    :param runs_diverged_from_version: Whether the test runs in this invocation did not all execute against the same version, which happens when a subset of runs was resubmitted after the original run. When true, version_id describes the most recent resubmit rather than every run., defaults to None
    :type runs_diverged_from_version: bool, optional
    :param created_at_unix_secs: Creation time of the test invocation in unix seconds
    :type created_at_unix_secs: int
    :param test_run_count: Number of test runs in this invocation
    :type test_run_count: int
    :param passed_count: Number of test runs that passed
    :type passed_count: int
    :param failed_count: Number of test runs that failed
    :type failed_count: int
    :param pending_count: Number of test runs that are pending
    :type pending_count: int
    :param cancelled_count: Number of test runs that were cancelled
    :type cancelled_count: int
    :param title: Display title of the test invocation: the user-provided name when set, otherwise the folder name, single test name, or test count.
    :type title: str
    :param access_info: The access information of the test invocation, defaults to None
    :type access_info: PermittedResourceAccessInfo, optional
    :param repeat_count: Number of times each test was repeated in this invocation, defaults to None
    :type repeat_count: int, optional
    :param cancelled: Whether this test invocation was cancelled, defaults to None
    :type cancelled: bool, optional
    :param credits_used: Total credits billed across test runs in this invocation. None when no run has cost data., defaults to None
    :type credits_used: PermittedTestInvocationSummaryResponseModelCreditsUsed, optional
    :param total_price: Total USD price across test runs in this invocation. None when no run has price data., defaults to None
    :type total_price: PermittedTestInvocationSummaryResponseModelTotalPrice, optional
    """

    id: str = Field(description="The ID of the test invocation")
    name: Optional[str] = Field(
        default=None,
        description="The user-provided name of the test invocation, if one was set.",
    )
    agent_id: Optional[str] = Field(
        default=None, description="The ID of the agent this test invocation belongs to"
    )
    branch_id: Optional[str] = Field(
        default=None, description="The ID of the branch this test invocation was run on"
    )
    version_id: Optional[str] = Field(
        default=None,
        description="The ID of the agent version this test invocation ran against. For draft or config-override runs this is the version those uncommitted changes were applied on top of. None only for runs recorded before this field existed.",
    )
    ran_against_draft: Optional[bool] = Field(
        default=None,
        description="Whether the run included uncommitted changes (a saved draft or an ad-hoc config override) layered on top of version_id.",
    )
    runs_diverged_from_version: Optional[bool] = Field(
        default=None,
        description="Whether the test runs in this invocation did not all execute against the same version, which happens when a subset of runs was resubmitted after the original run. When true, version_id describes the most recent resubmit rather than every run.",
    )
    created_at_unix_secs: int = Field(
        description="Creation time of the test invocation in unix seconds"
    )
    test_run_count: int = Field(description="Number of test runs in this invocation")
    passed_count: int = Field(description="Number of test runs that passed")
    failed_count: int = Field(description="Number of test runs that failed")
    pending_count: int = Field(description="Number of test runs that are pending")
    cancelled_count: int = Field(description="Number of test runs that were cancelled")
    title: str = Field(
        description="Display title of the test invocation: the user-provided name when set, otherwise the folder name, single test name, or test count."
    )
    access_info: Optional[PermittedResourceAccessInfo] = Field(
        default=None, description="The access information of the test invocation"
    )
    repeat_count: Optional[int] = Field(
        default=None,
        description="Number of times each test was repeated in this invocation",
    )
    cancelled: Optional[bool] = Field(
        default=None, description="Whether this test invocation was cancelled"
    )
    credits_used: Optional[PermittedTestInvocationSummaryResponseModelCreditsUsed] = (
        Field(
            default=None,
            description="Total credits billed across test runs in this invocation. None when no run has cost data.",
        )
    )
    total_price: Optional[PermittedTestInvocationSummaryResponseModelTotalPrice] = (
        Field(
            default=None,
            description="Total USD price across test runs in this invocation. None when no run has price data.",
        )
    )
