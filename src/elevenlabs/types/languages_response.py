from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .paired_languages_response import PairedLanguagesResponse
from .single_languages_response import SingleLanguagesResponse


# fernMode variant type for a shared-component member of LanguagesResponse
class LanguagesResponse_Pair(PairedLanguagesResponse):
    kind: Literal["pair"] = Field(
        default="pair",
        description="Indicates this response contains source-to-destination language pairs.",
    )


# fernMode variant type for a shared-component member of LanguagesResponse
class LanguagesResponse_Single(SingleLanguagesResponse):
    kind: Literal["single"] = Field(
        default="single",
        description="Indicates this response contains single languages (not source-to-destination pairs).",
    )


# Union type for LanguagesResponse
# Pydantic selects the member by the value of its "kind" field
LanguagesResponse = Annotated[
    Union[LanguagesResponse_Pair, LanguagesResponse_Single], Field(discriminator="kind")
]
# TypeAdapter for runtime validation of LanguagesResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

LanguagesResponse_adapter: TypeAdapter[Any] = TypeAdapter(LanguagesResponse)
