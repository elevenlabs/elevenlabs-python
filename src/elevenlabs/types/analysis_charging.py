from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .analysis_running_total import AnalysisRunningTotal
from .analysis_run_snapshot import AnalysisRunSnapshot


class AnalysisCharging(BaseModel):
    """Cost of running post-call analysis on this conversation. Present once an analysis pass has run, billed or not.

    :param total: Cumulative LLM cost of running post-call analysis on this conversation.
    :type total: AnalysisRunningTotal
    :param last_run: LLM cost of the most recent post-call analysis pass on this conversation.
    :type last_run: AnalysisRunSnapshot
    """

    total: AnalysisRunningTotal = Field(
        description="Cumulative LLM cost of running post-call analysis on this conversation."
    )
    last_run: AnalysisRunSnapshot = Field(
        description="LLM cost of the most recent post-call analysis pass on this conversation."
    )
