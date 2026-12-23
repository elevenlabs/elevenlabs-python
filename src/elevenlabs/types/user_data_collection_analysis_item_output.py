from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .analysis_llm import AnalysisLlm
from .data_collection_value_schema import DataCollectionValueSchema

UserDataCollectionAnalysisItemOutputSource = typing.Union[
    typing.Literal["user"], typing.Any
]

UserDataCollectionAnalysisItemOutputKind = typing.Union[
    typing.Literal["data_collection"], typing.Any
]


class UserDataCollectionAnalysisItemOutput(BaseModel):
    """UserDataCollectionAnalysisItemOutput

    :param name: name
    :type name: str
    :param source: source, defaults to None
    :type source: UserDataCollectionAnalysisItemOutputSource, optional
    :param llm: LLM to use for this item. If unset, the attaching agent's analysis_llm default is used., defaults to None
    :type llm: AnalysisLlm, optional
    :param kind: kind, defaults to None
    :type kind: UserDataCollectionAnalysisItemOutputKind, optional
    :param value_schema: Schema property for literal JSON types. IMPORTANT: Only ONE of the following fields can be set: description (LLM provides value), dynamic_variable (value from variable), is_system_provided (system provides value), constant_value (fixed value), or is_omitted (parameter is omitted). These are mutually exclusive.
    :type value_schema: DataCollectionValueSchema
    """

    name: str
    source: Optional[UserDataCollectionAnalysisItemOutputSource] = Field(default=None)
    llm: Optional[AnalysisLlm] = Field(
        default=None,
        description="LLM to use for this item. If unset, the attaching agent's analysis_llm default is used.",
    )
    kind: Optional[UserDataCollectionAnalysisItemOutputKind] = Field(default=None)
    value_schema: DataCollectionValueSchema = Field(
        description="Schema property for literal JSON types. IMPORTANT: Only ONE of the following fields can be set: description (LLM provides value), dynamic_variable (value from variable), is_system_provided (system provides value), constant_value (fixed value), or is_omitted (parameter is omitted). These are mutually exclusive."
    )
