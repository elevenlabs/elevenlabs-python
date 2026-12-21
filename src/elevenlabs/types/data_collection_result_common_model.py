from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .data_collection_json_schema_property import DataCollectionJsonSchemaProperty


class DataCollectionResultCommonModel(BaseModel):
    """DataCollectionResultCommonModel

    :param data_collection_id: data_collection_id
    :type data_collection_id: str
    :param name: name, defaults to None
    :type name: str, optional
    :param value: value, defaults to None
    :type value: Any, optional
    :param json_schema: json_schema, defaults to None
    :type json_schema: DataCollectionJsonSchemaProperty, optional
    :param rationale: rationale
    :type rationale: str
    """

    data_collection_id: str
    name: Optional[str] = Field(default=None)
    value: Optional[Any] = Field(default=None)
    json_schema: Optional[DataCollectionJsonSchemaProperty] = Field(default=None)
    rationale: str
