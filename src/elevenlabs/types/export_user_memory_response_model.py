from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .rendered_user_memory_entity import RenderedUserMemoryEntity


class ExportUserMemoryResponseModel(BaseModel):
    """ExportUserMemoryResponseModel

    :param agent_id: ID of the agent whose memory was exported.
    :type agent_id: str
    :param user_id: ID of the end user the export is about.
    :type user_id: str
    :param exported_at_unix_secs: When the export was taken.
    :type exported_at_unix_secs: int
    :param entities: Everything the agent remembers about the user, by who or what it is about, the user first. Includes what is no longer believed.
    :type entities: List[RenderedUserMemoryEntity]
    """

    agent_id: str = Field(description="ID of the agent whose memory was exported.")
    user_id: str = Field(description="ID of the end user the export is about.")
    exported_at_unix_secs: int = Field(description="When the export was taken.")
    entities: List[RenderedUserMemoryEntity] = Field(
        description="Everything the agent remembers about the user, by who or what it is about, the user first. Includes what is no longer believed."
    )
