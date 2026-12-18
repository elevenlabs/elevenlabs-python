from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .twilio_machine_detection_action import TwilioMachineDetectionAction
from .twilio_answered_by import TwilioAnsweredBy


class TwilioMachineDetectionRule(BaseModel):
    """Action to take on a live call for the given AMD verdicts.

    :param action: action
    :type action: TwilioMachineDetectionAction
    :param answered_by: Verdicts that trigger the action.
    :type answered_by: List[TwilioAnsweredBy]
    """

    action: TwilioMachineDetectionAction = Field(default="hang_up")
    answered_by: List[TwilioAnsweredBy] = Field(
        description="Verdicts that trigger the action."
    )
