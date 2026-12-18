from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .campaign_config_input import CampaignConfigInput


class ReplaceWorkspaceConfigRequest(BaseModel):
    """ReplaceWorkspaceConfigRequest

    :param expected_version: The `version` of the configuration being replaced. Omit it only to create the first configuration., defaults to None
    :type expected_version: int, optional
    :param config: config
    :type config: CampaignConfigInput
    """

    expected_version: Optional[int] = Field(
        default=None,
        description="The `version` of the configuration being replaced. Omit it only to create the first configuration.",
    )
    config: CampaignConfigInput
