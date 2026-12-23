from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .bucketing_status import BucketingStatus
from .test_run_result_summary import TestRunResultSummary
from .permitted_unit_test_run_response_model import PermittedUnitTestRunResponseModel


class PermittedGetTestSuiteInvocationResponseModel(BaseModel):
    """PermittedGetTestSuiteInvocationResponseModel

    :param id: id
    :type id: str
    :param name: The user-provided name of the test invocation, if one was set., defaults to None
    :type name: str, optional
    :param agent_id: agent_id, defaults to None
    :type agent_id: str, optional
    :param branch_id: branch_id, defaults to None
    :type branch_id: str, optional
    :param version_id: version_id, defaults to None
    :type version_id: str, optional
    :param ran_against_draft: ran_against_draft, defaults to None
    :type ran_against_draft: bool, optional
    :param created_at: created_at, defaults to None
    :type created_at: int, optional
    :param folder_id: folder_id, defaults to None
    :type folder_id: str, optional
    :param repeat_count: repeat_count, defaults to None
    :type repeat_count: int, optional
    :param cancelled: cancelled, defaults to None
    :type cancelled: bool, optional
    :param bucketing_status: None when repeat_count==1 (no bucketing). Otherwise tracks bucketing lifecycle., defaults to None
    :type bucketing_status: BucketingStatus, optional
    :param result_groups: result_groups, defaults to None
    :type result_groups: List[TestRunResultSummary], optional
    :param test_runs: test_runs
    :type test_runs: List[PermittedUnitTestRunResponseModel]
    """

    id: str
    name: Optional[str] = Field(
        default=None,
        description="The user-provided name of the test invocation, if one was set.",
    )
    agent_id: Optional[str] = Field(default=None)
    branch_id: Optional[str] = Field(default=None)
    version_id: Optional[str] = Field(default=None)
    ran_against_draft: Optional[bool] = Field(default=None)
    created_at: Optional[int] = Field(default=None)
    folder_id: Optional[str] = Field(default=None)
    repeat_count: Optional[int] = Field(default=None)
    cancelled: Optional[bool] = Field(default=None)
    bucketing_status: Optional[BucketingStatus] = Field(
        default=None,
        description="None when repeat_count==1 (no bucketing). Otherwise tracks bucketing lifecycle.",
    )
    result_groups: Optional[List[TestRunResultSummary]] = Field(default=None)
    test_runs: List[PermittedUnitTestRunResponseModel]
