import os
import typing

import httpx

from .base_client import AsyncBaseElevenLabs, BaseElevenLabs
from .conversational_ai_custom import AsyncConversationalAiClient, ConversationalAiClient
from .environment import ElevenLabsEnvironment
from .flows_custom import AsyncFlowsClient, FlowsClient
from .music_custom import AsyncMusicClient, MusicClient
from .realtime_tts import RealtimeTextToSpeechClient
from .speech_engine_custom import AsyncSpeechEngineClient, SpeechEngineClient
from .speech_to_text_custom import AsyncSpeechToTextClient, SpeechToTextClient
from .webhooks_custom import AsyncWebhooksClient, WebhooksClient


# this is used as the default value for optional parameters
OMIT = typing.cast(typing.Any, ...)


def get_base_url_host(base_url: str) -> str:
    return httpx.URL(base_url).host


class ElevenLabs(BaseElevenLabs):
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propogate to these functions.

    Parameters:
        - base_url: typing.Optional[str]. The base url to use for requests from the client.

        - environment: ElevenLabsEnvironment. The environment to use for requests from the client. from .environment import ElevenLabsEnvironment

        Defaults to ElevenLabsEnvironment.PRODUCTION

        - api_key: typing.Optional[str]. Defaults to the ELEVENLABS_API_KEY environment variable.

        - headers: typing.Optional[typing.Dict[str, str]]. Additional headers to send with every request.

        - timeout: typing.Optional[float]. The timeout to be used, in seconds, for requests by default the timeout is 240 seconds.

        - follow_redirects: typing.Optional[bool]. Whether the default httpx client should follow redirects. Defaults to True. Ignored when a custom `httpx_client` is supplied.

        - httpx_client: typing.Optional[httpx.Client]. The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.
    ---
    from elevenlabs.client import ElevenLabs

    client = ElevenLabs(
        api_key="YOUR_API_KEY",
    )
    """
    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: ElevenLabsEnvironment = ElevenLabsEnvironment.PRODUCTION,
        api_key: typing.Optional[str] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = 240,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None
    ):
        super().__init__(
            base_url=base_url,
            environment=environment,
            # Read the env var here, not as the default above, which would be fixed at import time.
            api_key=api_key if api_key is not None else os.getenv("ELEVENLABS_API_KEY"),
            headers=headers,
            timeout=timeout,
            follow_redirects=follow_redirects,
            httpx_client=httpx_client
        )
        self._text_to_speech = RealtimeTextToSpeechClient(client_wrapper=self._client_wrapper)
        self._webhooks = WebhooksClient(client_wrapper=self._client_wrapper)
        self._music = MusicClient(client_wrapper=self._client_wrapper)
        self._speech_to_text = SpeechToTextClient(client_wrapper=self._client_wrapper)
        self._speech_engine = SpeechEngineClient(client_wrapper=self._client_wrapper)
        self._flows = FlowsClient(client_wrapper=self._client_wrapper)
        self._conversational_ai = ConversationalAiClient(client_wrapper=self._client_wrapper)

    @property
    def text_to_speech(self) -> RealtimeTextToSpeechClient:
        return typing.cast(RealtimeTextToSpeechClient, self._text_to_speech)

    @property
    def webhooks(self) -> WebhooksClient:
        return typing.cast(WebhooksClient, self._webhooks)

    @property
    def music(self) -> MusicClient:
        return typing.cast(MusicClient, self._music)

    @property
    def speech_to_text(self) -> SpeechToTextClient:
        return typing.cast(SpeechToTextClient, self._speech_to_text)

    @property
    def speech_engine(self) -> SpeechEngineClient:
        return typing.cast(SpeechEngineClient, self._speech_engine)

    @property
    def flows(self) -> FlowsClient:
        return typing.cast(FlowsClient, self._flows)

    @property
    def conversational_ai(self) -> ConversationalAiClient:
        return typing.cast(ConversationalAiClient, self._conversational_ai)


class AsyncElevenLabs(AsyncBaseElevenLabs):
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propogate to these functions.

    Parameters:
        - base_url: typing.Optional[str]. The base url to use for requests from the client.

        - environment: ElevenLabsEnvironment. The environment to use for requests from the client. from .environment import ElevenLabsEnvironment

        Defaults to ElevenLabsEnvironment.PRODUCTION

        - api_key: typing.Optional[str]. Defaults to the ELEVENLABS_API_KEY environment variable.

        - headers: typing.Optional[typing.Dict[str, str]]. Additional headers to send with every request.

        - timeout: typing.Optional[float]. The timeout to be used, in seconds, for requests by default the timeout is 240 seconds.

        - follow_redirects: typing.Optional[bool]. Whether the default httpx client should follow redirects. Defaults to True. Ignored when a custom `httpx_client` is supplied.

        - httpx_client: typing.Optional[httpx.AsyncClient]. The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.
    ---
    from elevenlabs.client import AsyncElevenLabs

    client = AsyncElevenLabs(
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: ElevenLabsEnvironment = ElevenLabsEnvironment.PRODUCTION,
        api_key: typing.Optional[str] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = 240,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None
    ):
        super().__init__(
            base_url=base_url,
            environment=environment,
            # Read the env var here, not as the default above, which would be fixed at import time.
            api_key=api_key if api_key is not None else os.getenv("ELEVENLABS_API_KEY"),
            headers=headers,
            timeout=timeout,
            follow_redirects=follow_redirects,
            httpx_client=httpx_client
        )
        self._webhooks = AsyncWebhooksClient(client_wrapper=self._client_wrapper)
        self._music = AsyncMusicClient(client_wrapper=self._client_wrapper)
        self._speech_to_text = AsyncSpeechToTextClient(client_wrapper=self._client_wrapper)
        self._speech_engine = AsyncSpeechEngineClient(client_wrapper=self._client_wrapper)
        self._flows = AsyncFlowsClient(client_wrapper=self._client_wrapper)
        self._conversational_ai = AsyncConversationalAiClient(client_wrapper=self._client_wrapper)

    @property
    def webhooks(self) -> AsyncWebhooksClient:
        return typing.cast(AsyncWebhooksClient, self._webhooks)

    @property
    def music(self) -> AsyncMusicClient:
        return typing.cast(AsyncMusicClient, self._music)

    @property
    def speech_to_text(self) -> AsyncSpeechToTextClient:
        return typing.cast(AsyncSpeechToTextClient, self._speech_to_text)

    @property
    def speech_engine(self) -> AsyncSpeechEngineClient:
        return typing.cast(AsyncSpeechEngineClient, self._speech_engine)

    @property
    def flows(self) -> AsyncFlowsClient:
        return typing.cast(AsyncFlowsClient, self._flows)

    @property
    def conversational_ai(self) -> AsyncConversationalAiClient:
        return typing.cast(AsyncConversationalAiClient, self._conversational_ai)
