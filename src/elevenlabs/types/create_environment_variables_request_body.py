from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .create_string_environment_variable_request import (
    CreateStringEnvironmentVariableRequest,
)
from .create_secret_environment_variable_request import (
    CreateSecretEnvironmentVariableRequest,
)
from .create_auth_connection_environment_variable_request import (
    CreateAuthConnectionEnvironmentVariableRequest,
)


# fernMode variant type for a shared-component member of CreateEnvironmentVariablesRequestBody
class CreateEnvironmentVariablesRequestBody_String(
    CreateStringEnvironmentVariableRequest
):
    type: Literal["string"] = Field(default="string")


# fernMode variant type for a shared-component member of CreateEnvironmentVariablesRequestBody
class CreateEnvironmentVariablesRequestBody_Secret(
    CreateSecretEnvironmentVariableRequest
):
    type: Literal["secret"] = Field(default="secret")


# fernMode variant type for a shared-component member of CreateEnvironmentVariablesRequestBody
class CreateEnvironmentVariablesRequestBody_AuthConnection(
    CreateAuthConnectionEnvironmentVariableRequest
):
    type: Literal["auth_connection"] = Field(default="auth_connection")


# Union type for CreateEnvironmentVariablesRequestBody
# Pydantic selects the member by the value of its "type" field
CreateEnvironmentVariablesRequestBody = Annotated[
    Union[
        CreateEnvironmentVariablesRequestBody_String,
        CreateEnvironmentVariablesRequestBody_Secret,
        CreateEnvironmentVariablesRequestBody_AuthConnection,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CreateEnvironmentVariablesRequestBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateEnvironmentVariablesRequestBody_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateEnvironmentVariablesRequestBody
)
