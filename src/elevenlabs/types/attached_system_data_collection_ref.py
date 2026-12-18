from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .system_data_collection_id import SystemDataCollectionId
from .analysis_scope import AnalysisScope

AttachedSystemDataCollectionRefSource = typing.Union[
    typing.Literal["system"], typing.Any
]


class AttachedSystemDataCollectionRef(BaseModel):
    """AttachedSystemDataCollectionRef

    :param source: source
    :type source: AttachedSystemDataCollectionRefSource
    :param analysis_item_id: analysis_item_id
    :type analysis_item_id: SystemDataCollectionId
    :param scope: scope, defaults to None
    :type scope: AnalysisScope, optional
    """

    source: AttachedSystemDataCollectionRefSource = Field(default="system")
    analysis_item_id: SystemDataCollectionId = Field(
        default="__system_data_collection_topic"
    )
    scope: Optional[AnalysisScope] = Field(default=None)
