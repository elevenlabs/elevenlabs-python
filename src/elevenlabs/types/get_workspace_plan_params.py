from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

GetWorkspacePlanParamsSmbToolType = typing.Union[
    typing.Literal["get_workspace_plan"], typing.Any
]


class GetWorkspacePlanParams(BaseModel):
    """Read the workspace's current Reception plan and its hard limits. Call this before answering any plan, pricing, trial, or limit question so the assistant stops guessing (e.g. telling a paying owner they're on the trial, or hallucinating concurrent-call / receptionist / voice-cloning caps). The tool exposes only the shape of the plan — a display name; whether it's trial / paid / untiered; the entitlement caps (max receptionists, phone numbers, active locations, team members, concurrent calls, voice-cloning quota) alongside the current counts; and whether there's a payment issue. It deliberately does NOT return list prices or dollar amounts, nor the trial / renewal end date: pricing and renewal dates are a product decision and live in the Settings > Billing plan picker.

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: GetWorkspacePlanParamsSmbToolType, optional
    """

    smb_tool_type: Optional[GetWorkspacePlanParamsSmbToolType] = Field(default=None)
