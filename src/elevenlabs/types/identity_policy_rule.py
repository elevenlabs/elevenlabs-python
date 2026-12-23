from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .identity_verification_method import IdentityVerificationMethod


class IdentityPolicyRule(BaseModel):
    """Recognizes an end user the conversation established by `verification_method`. Fields a rule gains later narrow what it matches and default to matching anything, so a stored rule keeps its meaning.

    :param verification_method: verification_method
    :type verification_method: IdentityVerificationMethod
    """

    verification_method: IdentityVerificationMethod
