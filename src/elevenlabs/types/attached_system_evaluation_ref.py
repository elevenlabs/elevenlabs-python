from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .system_evaluation_id import SystemEvaluationId
from .analysis_scope import AnalysisScope

AttachedSystemEvaluationRefSource = typing.Union[typing.Literal["system"], typing.Any]


class AttachedSystemEvaluationRef(BaseModel):
    """AttachedSystemEvaluationRef

    :param source: source
    :type source: AttachedSystemEvaluationRefSource
    :param analysis_item_id: analysis_item_id
    :type analysis_item_id: SystemEvaluationId
    :param scope: scope, defaults to None
    :type scope: AnalysisScope, optional
    :param weight: Relative weight of this evaluation in the conversation's success score: its share is the weight divided by the sum of the weights. Unset counts as the average of the weights that are set; 0 leaves it out of the success result and score., defaults to None
    :type weight: float, optional
    """

    source: AttachedSystemEvaluationRefSource = Field(default="system")
    analysis_item_id: SystemEvaluationId
    scope: Optional[AnalysisScope] = Field(default=None)
    weight: Optional[float] = Field(
        default=None,
        description="Relative weight of this evaluation in the conversation's success score: its share is the weight divided by the sum of the weights. Unset counts as the average of the weights that are set; 0 leaves it out of the success result and score.",
    )
