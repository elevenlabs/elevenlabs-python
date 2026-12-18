from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .twilio_machine_detection_mode import TwilioMachineDetectionMode
from .twilio_machine_detection_rule import TwilioMachineDetectionRule


class TwilioMachineDetectionConfig(BaseModel):
    """How to run Twilio's carrier-level answering machine detection (AMD) on a call.

    :param mode: Which Twilio answering-machine-detection (AMD) mode to request for a call. `enable` returns a verdict as soon as Twilio can tell a human from a machine. `detect_message_end` additionally waits for the greeting to finish, which is what distinguishes the `machine_end_*` verdicts, at the cost of a later result., defaults to None
    :type mode: TwilioMachineDetectionMode, optional
    :param actions: Actions to take on the call per AMD verdict. Each action can appear in at most one rule, so list all of its verdicts together. Verdicts without a rule leave the call running., defaults to None
    :type actions: List[TwilioMachineDetectionRule], optional
    """

    mode: Optional[TwilioMachineDetectionMode] = Field(
        default=None,
        description="Which Twilio answering-machine-detection (AMD) mode to request for a call. `enable` returns a verdict as soon as Twilio can tell a human from a machine. `detect_message_end` additionally waits for the greeting to finish, which is what distinguishes the `machine_end_*` verdicts, at the cost of a later result.",
    )
    actions: Optional[List[TwilioMachineDetectionRule]] = Field(
        default=None,
        description="Actions to take on the call per AMD verdict. Each action can appear in at most one rule, so list all of its verdicts together. Verdicts without a rule leave the call running.",
    )
