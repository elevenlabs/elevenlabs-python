from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .interval_placement import IntervalPlacement


class RetryPolicy(BaseModel):
    """RetryPolicy

    :param retry_delay_seconds: How long to wait before a short retry., defaults to None
    :type retry_delay_seconds: int, optional
    :param max_short_retries: Retries a calling window allows after a failed call. Once used up, the next retry waits for the following window, which starts afresh., defaults to None
    :type max_short_retries: int, optional
    :param max_total_calls: The most calls a lead gets, counting the first., defaults to None
    :type max_total_calls: int, optional
    :param max_callbacks: The most callbacks to honor for one number., defaults to None
    :type max_callbacks: int, optional
    :param max_redirects: The most times a lead follows a request to call another number., defaults to None
    :type max_redirects: int, optional
    :param interval_placement: interval_placement, defaults to None
    :type interval_placement: IntervalPlacement, optional
    :param rotate_step_seconds: How far `rotate` placement moves each call. Only used by `rotate`., defaults to None
    :type rotate_step_seconds: int, optional
    :param max_consecutive_failures_per_number: Calls to one number that may fail in a row before the lead moves on to its next listed number, or ends when there is none. An answered call, or a redirect to a new number, restarts the count. Unset leaves only `max_total_calls`., defaults to None
    :type max_consecutive_failures_per_number: int, optional
    """

    retry_delay_seconds: Optional[int] = Field(
        default=None, description="How long to wait before a short retry."
    )
    max_short_retries: Optional[int] = Field(
        default=None,
        description="Retries a calling window allows after a failed call. Once used up, the next retry waits for the following window, which starts afresh.",
    )
    max_total_calls: Optional[int] = Field(
        default=None, description="The most calls a lead gets, counting the first."
    )
    max_callbacks: Optional[int] = Field(
        default=None, description="The most callbacks to honor for one number."
    )
    max_redirects: Optional[int] = Field(
        default=None,
        description="The most times a lead follows a request to call another number.",
    )
    interval_placement: Optional[IntervalPlacement] = Field(default=None)
    rotate_step_seconds: Optional[int] = Field(
        default=None,
        description="How far `rotate` placement moves each call. Only used by `rotate`.",
    )
    max_consecutive_failures_per_number: Optional[int] = Field(
        default=None,
        description="Calls to one number that may fail in a row before the lead moves on to its next listed number, or ends when there is none. An answered call, or a redirect to a new number, restarts the count. Unset leaves only `max_total_calls`.",
    )
