from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BodyRevertABranchToAVersionV1ConvaiAgentsAgentIdBranchesBranchIdRevertPost(
    BaseModel
):
    """BodyRevertABranchToAVersionV1ConvaiAgentsAgentIdBranchesBranchIdRevertPost

    :param version_id: Version of the agent whose content the branch goes back to.
    :type version_id: str
    :param expected_tip_version_id: Tip version of the branch the caller last saw. If the branch has a different tip when the revert runs, nothing changes and the request fails with 409 `branch_tip_changed`: load the branch again and retry.
    :type expected_tip_version_id: str
    """

    version_id: str = Field(
        description="Version of the agent whose content the branch goes back to."
    )
    expected_tip_version_id: str = Field(
        description="Tip version of the branch the caller last saw. If the branch has a different tip when the revert runs, nothing changes and the request fails with 409 `branch_tip_changed`: load the branch again and retry."
    )
