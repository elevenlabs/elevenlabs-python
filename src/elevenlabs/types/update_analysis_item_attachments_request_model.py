from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .analysis_item_source import AnalysisItemSource
from .analysis_item_attachment_destination import AnalysisItemAttachmentDestination


class UpdateAnalysisItemAttachmentsRequestModel(BaseModel):
    """UpdateAnalysisItemAttachmentsRequestModel

    :param source: source
    :type source: AnalysisItemSource
    :param attach: attach, defaults to None
    :type attach: List[AnalysisItemAttachmentDestination], optional
    :param detach: detach, defaults to None
    :type detach: List[AnalysisItemAttachmentDestination], optional
    """

    source: AnalysisItemSource
    attach: Optional[List[AnalysisItemAttachmentDestination]] = Field(default=None)
    detach: Optional[List[AnalysisItemAttachmentDestination]] = Field(default=None)
