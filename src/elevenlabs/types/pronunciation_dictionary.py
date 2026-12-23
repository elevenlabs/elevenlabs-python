from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .pronunciation_dictionary_alias_rule_request_model import (
    PronunciationDictionaryAliasRuleRequestModel,
)
from .pronunciation_dictionary_phoneme_rule_request_model import (
    PronunciationDictionaryPhonemeRuleRequestModel,
)


class PronunciationDictionary(BaseModel):
    """PronunciationDictionary

    :param rules: List of pronunciation rules. Rule can be either: an alias rule: {'string_to_replace': 'a', 'type': 'alias', 'alias': 'b', } or a phoneme rule: {'string_to_replace': 'a', 'type': 'phoneme', 'phoneme': 'b', 'alphabet': 'ipa' }
    :type rules: List[PronunciationDictionaryRule]
    """

    rules: List[PronunciationDictionaryRule] = Field(
        description="List of pronunciation rules. Rule can be either: an alias rule: {'string_to_replace': 'a', 'type': 'alias', 'alias': 'b', } or a phoneme rule: {'string_to_replace': 'a', 'type': 'phoneme', 'phoneme': 'b', 'alphabet': 'ipa' }"
    )


# fernMode variant type for a shared-component member of PronunciationDictionaryRule
class PronunciationDictionaryRule_Alias(PronunciationDictionaryAliasRuleRequestModel):
    type: Literal["alias"] = Field(default="alias", description="The type of the rule.")


# fernMode variant type for a shared-component member of PronunciationDictionaryRule
class PronunciationDictionaryRule_Phoneme(
    PronunciationDictionaryPhonemeRuleRequestModel
):
    type: Literal["phoneme"] = Field(
        default="phoneme", description="The type of the rule."
    )


# Union type for PronunciationDictionaryRule
# Pydantic selects the member by the value of its "type" field
PronunciationDictionaryRule = Annotated[
    Union[PronunciationDictionaryRule_Alias, PronunciationDictionaryRule_Phoneme],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PronunciationDictionaryRule
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PronunciationDictionaryRule_adapter: TypeAdapter[Any] = TypeAdapter(
    PronunciationDictionaryRule
)


# Rebuild model to resolve forward references from submodels
PronunciationDictionary.model_rebuild()
