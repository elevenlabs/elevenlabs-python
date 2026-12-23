from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .create_o_auth_2_client_creds_request import CreateOAuth2ClientCredsRequest
from .create_custom_header_auth_request import CreateCustomHeaderAuthRequest
from .create_basic_auth_request import CreateBasicAuthRequest
from .create_bearer_auth_request import CreateBearerAuthRequest
from .create_o_auth_2_jwt_request import CreateOAuth2JwtRequest
from .create_private_key_jwt_request import CreatePrivateKeyJwtRequest
from .create_mtls_auth_request import CreateMtlsAuthRequest


# fernMode variant type for a shared-component member of CreateAuthConnectionsRequestBody
class CreateAuthConnectionsRequestBody_Oauth2ClientCredentials(
    CreateOAuth2ClientCredsRequest
):
    auth_type: Literal["oauth2_client_credentials"] = Field(
        default="oauth2_client_credentials"
    )


# fernMode variant type for a shared-component member of CreateAuthConnectionsRequestBody
class CreateAuthConnectionsRequestBody_CustomHeaderAuth(CreateCustomHeaderAuthRequest):
    auth_type: Literal["custom_header_auth"] = Field(default="custom_header_auth")


# fernMode variant type for a shared-component member of CreateAuthConnectionsRequestBody
class CreateAuthConnectionsRequestBody_BasicAuth(CreateBasicAuthRequest):
    auth_type: Literal["basic_auth"] = Field(default="basic_auth")


# fernMode variant type for a shared-component member of CreateAuthConnectionsRequestBody
class CreateAuthConnectionsRequestBody_BearerAuth(CreateBearerAuthRequest):
    auth_type: Literal["bearer_auth"] = Field(default="bearer_auth")


# fernMode variant type for a shared-component member of CreateAuthConnectionsRequestBody
class CreateAuthConnectionsRequestBody_Oauth2Jwt(CreateOAuth2JwtRequest):
    auth_type: Literal["oauth2_jwt"] = Field(default="oauth2_jwt")


# fernMode variant type for a shared-component member of CreateAuthConnectionsRequestBody
class CreateAuthConnectionsRequestBody_PrivateKeyJwt(CreatePrivateKeyJwtRequest):
    auth_type: Literal["private_key_jwt"] = Field(default="private_key_jwt")


# fernMode variant type for a shared-component member of CreateAuthConnectionsRequestBody
class CreateAuthConnectionsRequestBody_Mtls(CreateMtlsAuthRequest):
    auth_type: Literal["mtls"] = Field(default="mtls")


# Union type for CreateAuthConnectionsRequestBody
# Pydantic selects the member by the value of its "auth_type" field
CreateAuthConnectionsRequestBody = Annotated[
    Union[
        CreateAuthConnectionsRequestBody_Oauth2ClientCredentials,
        CreateAuthConnectionsRequestBody_CustomHeaderAuth,
        CreateAuthConnectionsRequestBody_BasicAuth,
        CreateAuthConnectionsRequestBody_BearerAuth,
        CreateAuthConnectionsRequestBody_Oauth2Jwt,
        CreateAuthConnectionsRequestBody_PrivateKeyJwt,
        CreateAuthConnectionsRequestBody_Mtls,
    ],
    Field(discriminator="auth_type"),
]
# TypeAdapter for runtime validation of CreateAuthConnectionsRequestBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateAuthConnectionsRequestBody_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateAuthConnectionsRequestBody
)
