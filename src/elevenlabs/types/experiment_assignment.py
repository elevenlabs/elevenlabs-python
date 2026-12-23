from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .experiment_assignment_source import ExperimentAssignmentSource


class ExperimentAssignment(BaseModel):
    """Experiment membership recorded on a conversation.

    :param key: Experiment key.
    :type key: str
    :param variant: Variant identifier: the branch id for server_branch, or the client-supplied variant for client_declared.
    :type variant: str
    :param source: source
    :type source: ExperimentAssignmentSource
    :param experiment_id: The AgentExperiment id, when the assignment maps to a registered experiment., defaults to None
    :type experiment_id: str, optional
    """

    key: str = Field(description="Experiment key.")
    variant: str = Field(
        description="Variant identifier: the branch id for server_branch, or the client-supplied variant for client_declared."
    )
    source: ExperimentAssignmentSource
    experiment_id: Optional[str] = Field(
        default=None,
        description="The AgentExperiment id, when the assignment maps to a registered experiment.",
    )
