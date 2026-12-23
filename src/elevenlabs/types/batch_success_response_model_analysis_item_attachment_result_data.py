from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .analysis_item_attachment_result_data import AnalysisItemAttachmentResultData

BatchSuccessResponseModelAnalysisItemAttachmentResultDataStatus = typing.Union[
    typing.Literal["success"], typing.Any
]


class BatchSuccessResponseModelAnalysisItemAttachmentResultData(BaseModel):
    """BatchSuccessResponseModelAnalysisItemAttachmentResultData

    :param status: status
    :type status: BatchSuccessResponseModelAnalysisItemAttachmentResultDataStatus
    :param data: data
    :type data: AnalysisItemAttachmentResultData
    """

    status: BatchSuccessResponseModelAnalysisItemAttachmentResultDataStatus = Field(
        default="success"
    )
    data: AnalysisItemAttachmentResultData
