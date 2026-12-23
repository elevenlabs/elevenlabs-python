from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .agent_deployment_source import AgentDeploymentSource
from .resource_access_info import ResourceAccessInfo


class AgentDeploymentHistoryItem(BaseModel):
    """AgentDeploymentHistoryItem

    :param id: ID of the deployment
    :type id: str
    :param traffic_percentage_branch_id_map: Map of branch IDs to traffic percentages, defaults to None
    :type traffic_percentage_branch_id_map: Dict[str, float], optional
    :param deployed_at_unix_secs: Unix timestamp of when the traffic split was applied
    :type deployed_at_unix_secs: int
    :param is_active: Whether this is the live traffic split
    :type is_active: bool
    :param source: What caused this traffic split change. Null for deployments created before this was recorded., defaults to None
    :type source: AgentDeploymentSource, optional
    :param access_info: Access information for the deployment, including who created it, defaults to None
    :type access_info: ResourceAccessInfo, optional
    """

    id: str = Field(description="ID of the deployment")
    traffic_percentage_branch_id_map: Optional[Dict[str, float]] = Field(
        default=None, description="Map of branch IDs to traffic percentages"
    )
    deployed_at_unix_secs: int = Field(
        description="Unix timestamp of when the traffic split was applied"
    )
    is_active: bool = Field(description="Whether this is the live traffic split")
    source: Optional[AgentDeploymentSource] = Field(
        default=None,
        description="What caused this traffic split change. Null for deployments created before this was recorded.",
    )
    access_info: Optional[ResourceAccessInfo] = Field(
        default=None,
        description="Access information for the deployment, including who created it",
    )
