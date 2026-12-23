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


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_Oauth2ClientCredentials(
    OAuth2ClientCredsResponse
):
    auth_type: Literal["oauth2_client_credentials"] = Field(
        default="oauth2_client_credentials"
    )


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_RefreshTokenAuth(
    RefreshTokenAuthResponse
):
    auth_type: Literal["refresh_token_auth"] = Field(default="refresh_token_auth")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_Oauth2PasswordGrant(
    OAuth2PasswordGrantResponse
):
    auth_type: Literal["oauth2_password_grant"] = Field(default="oauth2_password_grant")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_BasicAuth(BasicAuthResponse):
    auth_type: Literal["basic_auth"] = Field(default="basic_auth")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_BearerAuth(BearerAuthResponse):
    auth_type: Literal["bearer_auth"] = Field(default="bearer_auth")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_Oauth2Jwt(OAuth2JwtResponse):
    auth_type: Literal["oauth2_jwt"] = Field(default="oauth2_jwt")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_PrivateKeyJwt(
    PrivateKeyJwtResponse
):
    auth_type: Literal["private_key_jwt"] = Field(default="private_key_jwt")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_Mtls(MtlsAuthResponse):
    auth_type: Literal["mtls"] = Field(default="mtls")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_CustomHeaderAuth(
    CustomHeaderAuthResponse
):
    auth_type: Literal["custom_header_auth"] = Field(default="custom_header_auth")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_ApiIntegrationOauth2AuthCode(
    ApiIntegrationOAuth2AuthCodeResponse
):
    auth_type: Literal["api_integration_oauth2_auth_code"] = Field(
        default="api_integration_oauth2_auth_code"
    )


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_ApiIntegrationOauth2CustomApp(
    ApiIntegrationOAuth2CustomAppResponse
):
    auth_type: Literal["api_integration_oauth2_custom_app"] = Field(
        default="api_integration_oauth2_custom_app"
    )


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_WhatsappAuth(WhatsAppAuthResponse):
    auth_type: Literal["whatsapp_auth"] = Field(default="whatsapp_auth")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_SlackBotAuth(SlackBotAuthResponse):
    auth_type: Literal["slack_bot_auth"] = Field(default="slack_bot_auth")


# fernMode variant type for a shared-component member of ListAuthConnectionsResponseAuthConnectionsItem
class ListAuthConnectionsResponseAuthConnectionsItem_UrlSecret(UrlSecretAuthResponse):
    auth_type: Literal["url_secret"] = Field(default="url_secret")


# Union type for ListAuthConnectionsResponseAuthConnectionsItem
# Pydantic selects the member by the value of its "auth_type" field
ListAuthConnectionsResponseAuthConnectionsItem = Annotated[
    Union[
        ListAuthConnectionsResponseAuthConnectionsItem_Oauth2ClientCredentials,
        ListAuthConnectionsResponseAuthConnectionsItem_RefreshTokenAuth,
        ListAuthConnectionsResponseAuthConnectionsItem_Oauth2PasswordGrant,
        ListAuthConnectionsResponseAuthConnectionsItem_BasicAuth,
        ListAuthConnectionsResponseAuthConnectionsItem_BearerAuth,
        ListAuthConnectionsResponseAuthConnectionsItem_Oauth2Jwt,
        ListAuthConnectionsResponseAuthConnectionsItem_PrivateKeyJwt,
        ListAuthConnectionsResponseAuthConnectionsItem_Mtls,
        ListAuthConnectionsResponseAuthConnectionsItem_CustomHeaderAuth,
        ListAuthConnectionsResponseAuthConnectionsItem_ApiIntegrationOauth2AuthCode,
        ListAuthConnectionsResponseAuthConnectionsItem_ApiIntegrationOauth2CustomApp,
        ListAuthConnectionsResponseAuthConnectionsItem_WhatsappAuth,
        ListAuthConnectionsResponseAuthConnectionsItem_SlackBotAuth,
        ListAuthConnectionsResponseAuthConnectionsItem_UrlSecret,
    ],
    Field(discriminator="auth_type"),
]
# TypeAdapter for runtime validation of ListAuthConnectionsResponseAuthConnectionsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ListAuthConnectionsResponseAuthConnectionsItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ListAuthConnectionsResponseAuthConnectionsItem
)


class ListAuthConnectionsResponse(BaseModel):
    """ListAuthConnectionsResponse

    :param auth_connections: auth_connections
    :type auth_connections: List[ListAuthConnectionsResponseAuthConnectionsItem]
    """

    auth_connections: List[ListAuthConnectionsResponseAuthConnectionsItem]
