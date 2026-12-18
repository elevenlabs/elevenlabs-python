from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BodyCommentOnAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdCommentsPost(
    BaseModel
):
    """BodyCommentOnAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsMergeProposalIdCommentsPost

    :param body: The comment text. Markdown is supported.
    :type body: str
    """

    body: str = Field(description="The comment text. Markdown is supported.")
