from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class LeadsProgress(BaseModel):
    """LeadsProgress

    :param total: total
    :type total: int
    :param uncalled: Unfinished leads whose first call hasn't been placed yet.
    :type uncalled: int
    :param leads_needing_attention: Unfinished leads whose next call an attention item holds back.
    :type leads_needing_attention: int
    :param active: Other unfinished leads: a call under way, awaiting analysis or a follow-up.
    :type active: int
    :param finished: Leads that won't be called again.
    :type finished: int
    :param finished_by_disposition: Finished leads by why they finished. Missing keys mean none.
    :type finished_by_disposition: Dict[str, int]
    """

    total: int
    uncalled: int = Field(
        description="Unfinished leads whose first call hasn't been placed yet."
    )
    leads_needing_attention: int = Field(
        description="Unfinished leads whose next call an attention item holds back."
    )
    active: int = Field(
        description="Other unfinished leads: a call under way, awaiting analysis or a follow-up."
    )
    finished: int = Field(description="Leads that won't be called again.")
    finished_by_disposition: Dict[str, int] = Field(
        description="Finished leads by why they finished. Missing keys mean none."
    )
