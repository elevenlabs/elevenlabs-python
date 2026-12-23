from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .o_auth_2_client_creds_response import OAuth2ClientCredsResponse
from .refresh_token_auth_response import RefreshTokenAuthResponse
from .o_auth_2_password_grant_response import OAuth2PasswordGrantResponse
from .basic_auth_response import BasicAuthResponse
from .bearer_auth_response import BearerAuthResponse
from .o_auth_2_jwt_response import OAuth2JwtResponse
from .private_key_jwt_response import PrivateKeyJwtResponse
from .mtls_auth_response import MtlsAuthResponse
from .custom_header_auth_response import CustomHeaderAuthResponse
from .api_integration_o_auth_2_auth_code_response import (
    ApiIntegrationOAuth2AuthCodeResponse,
)
from .api_integration_o_auth_2_custom_app_response import (
    ApiIntegrationOAuth2CustomAppResponse,
)
from .whats_app_auth_response import WhatsAppAuthResponse
from .slack_bot_auth_response import SlackBotAuthResponse
from .url_secret_auth_response import UrlSecretAuthResponse


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_Oauth2ClientCredentials(OAuth2ClientCredsResponse):
    auth_type: Literal["oauth2_client_credentials"] = Field(
        default="oauth2_client_credentials"
    )


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_RefreshTokenAuth(RefreshTokenAuthResponse):
    auth_type: Literal["refresh_token_auth"] = Field(default="refresh_token_auth")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_Oauth2PasswordGrant(OAuth2PasswordGrantResponse):
    auth_type: Literal["oauth2_password_grant"] = Field(default="oauth2_password_grant")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_BasicAuth(BasicAuthResponse):
    auth_type: Literal["basic_auth"] = Field(default="basic_auth")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_BearerAuth(BearerAuthResponse):
    auth_type: Literal["bearer_auth"] = Field(default="bearer_auth")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_Oauth2Jwt(OAuth2JwtResponse):
    auth_type: Literal["oauth2_jwt"] = Field(default="oauth2_jwt")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_PrivateKeyJwt(PrivateKeyJwtResponse):
    auth_type: Literal["private_key_jwt"] = Field(default="private_key_jwt")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_Mtls(MtlsAuthResponse):
    auth_type: Literal["mtls"] = Field(default="mtls")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_CustomHeaderAuth(CustomHeaderAuthResponse):
    auth_type: Literal["custom_header_auth"] = Field(default="custom_header_auth")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_ApiIntegrationOauth2AuthCode(
    ApiIntegrationOAuth2AuthCodeResponse
):
    auth_type: Literal["api_integration_oauth2_auth_code"] = Field(
        default="api_integration_oauth2_auth_code"
    )


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_ApiIntegrationOauth2CustomApp(
    ApiIntegrationOAuth2CustomAppResponse
):
    auth_type: Literal["api_integration_oauth2_custom_app"] = Field(
        default="api_integration_oauth2_custom_app"
    )


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_WhatsappAuth(WhatsAppAuthResponse):
    auth_type: Literal["whatsapp_auth"] = Field(default="whatsapp_auth")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_SlackBotAuth(SlackBotAuthResponse):
    auth_type: Literal["slack_bot_auth"] = Field(default="slack_bot_auth")


# fernMode variant type for a shared-component member of CreateAuthConnectionsResponse
class CreateAuthConnectionsResponse_UrlSecret(UrlSecretAuthResponse):
    auth_type: Literal["url_secret"] = Field(default="url_secret")


# Union type for CreateAuthConnectionsResponse
# Pydantic selects the member by the value of its "auth_type" field
CreateAuthConnectionsResponse = Annotated[
    Union[
        CreateAuthConnectionsResponse_Oauth2ClientCredentials,
        CreateAuthConnectionsResponse_RefreshTokenAuth,
        CreateAuthConnectionsResponse_Oauth2PasswordGrant,
        CreateAuthConnectionsResponse_BasicAuth,
        CreateAuthConnectionsResponse_BearerAuth,
        CreateAuthConnectionsResponse_Oauth2Jwt,
        CreateAuthConnectionsResponse_PrivateKeyJwt,
        CreateAuthConnectionsResponse_Mtls,
        CreateAuthConnectionsResponse_CustomHeaderAuth,
        CreateAuthConnectionsResponse_ApiIntegrationOauth2AuthCode,
        CreateAuthConnectionsResponse_ApiIntegrationOauth2CustomApp,
        CreateAuthConnectionsResponse_WhatsappAuth,
        CreateAuthConnectionsResponse_SlackBotAuth,
        CreateAuthConnectionsResponse_UrlSecret,
    ],
    Field(discriminator="auth_type"),
]
# TypeAdapter for runtime validation of CreateAuthConnectionsResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateAuthConnectionsResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateAuthConnectionsResponse
)
