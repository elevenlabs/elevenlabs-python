from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .update_o_auth_2_client_creds_request import UpdateOAuth2ClientCredsRequest
from .update_basic_auth_request import UpdateBasicAuthRequest
from .update_bearer_auth_request import UpdateBearerAuthRequest
from .update_o_auth_2_jwt_request import UpdateOAuth2JwtRequest
from .update_mtls_auth_request import UpdateMtlsAuthRequest


# fernMode variant type for a shared-component member of UpdateAuthConnectionsRequestBody
class UpdateAuthConnectionsRequestBody_Oauth2ClientCredentials(
    UpdateOAuth2ClientCredsRequest
):
    auth_type: Literal["oauth2_client_credentials"] = Field(
        default="oauth2_client_credentials"
    )


# fernMode variant type for a shared-component member of UpdateAuthConnectionsRequestBody
class UpdateAuthConnectionsRequestBody_BasicAuth(UpdateBasicAuthRequest):
    auth_type: Literal["basic_auth"] = Field(default="basic_auth")


# fernMode variant type for a shared-component member of UpdateAuthConnectionsRequestBody
class UpdateAuthConnectionsRequestBody_BearerAuth(UpdateBearerAuthRequest):
    auth_type: Literal["bearer_auth"] = Field(default="bearer_auth")


# fernMode variant type for a shared-component member of UpdateAuthConnectionsRequestBody
class UpdateAuthConnectionsRequestBody_Oauth2Jwt(UpdateOAuth2JwtRequest):
    auth_type: Literal["oauth2_jwt"] = Field(default="oauth2_jwt")


# fernMode variant type for a shared-component member of UpdateAuthConnectionsRequestBody
class UpdateAuthConnectionsRequestBody_Mtls(UpdateMtlsAuthRequest):
    auth_type: Literal["mtls"] = Field(default="mtls")


# Union type for UpdateAuthConnectionsRequestBody
# Pydantic selects the member by the value of its "auth_type" field
UpdateAuthConnectionsRequestBody = Annotated[
    Union[
        UpdateAuthConnectionsRequestBody_Oauth2ClientCredentials,
        UpdateAuthConnectionsRequestBody_BasicAuth,
        UpdateAuthConnectionsRequestBody_BearerAuth,
        UpdateAuthConnectionsRequestBody_Oauth2Jwt,
        UpdateAuthConnectionsRequestBody_Mtls,
    ],
    Field(discriminator="auth_type"),
]
# TypeAdapter for runtime validation of UpdateAuthConnectionsRequestBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdateAuthConnectionsRequestBody_adapter: TypeAdapter[Any] = TypeAdapter(
    UpdateAuthConnectionsRequestBody
)
