from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .campaign_config_output import CampaignConfigOutput


class WorkspaceConfigResponse(BaseModel):
    """WorkspaceConfigResponse

    :param version: Increases with every replacement; send it as `expected_version`.
    :type version: int
    :param config: config
    :type config: CampaignConfigOutput
    """

    version: int = Field(
        description="Increases with every replacement; send it as `expected_version`."
    )
    config: CampaignConfigOutput
