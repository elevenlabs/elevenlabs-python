from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .permitted_file_input_config import PermittedFileInputConfig
from .withheld import Withheld
from .client_event import ClientEvent
from .dtmf_input_config import DtmfInputConfig
from .background_sound_config import BackgroundSoundConfig

# Union type for PermittedConversationConfigMaxDurationSeconds
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigMaxDurationSeconds = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedConversationConfigMaxDurationSeconds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigMaxDurationSeconds_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationConfigMaxDurationSeconds
)


# Union type for PermittedConversationConfigMaxDurationWarningSeconds
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigMaxDurationWarningSeconds = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedConversationConfigMaxDurationWarningSeconds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigMaxDurationWarningSeconds_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedConversationConfigMaxDurationWarningSeconds)
)


# Union type for PermittedConversationConfigClientEvents
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigClientEvents = Union[List[ClientEvent], Withheld]
# TypeAdapter for runtime validation of PermittedConversationConfigClientEvents
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigClientEvents_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationConfigClientEvents
)


# Union type for PermittedConversationConfigMonitoringEnabled
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigMonitoringEnabled = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedConversationConfigMonitoringEnabled
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigMonitoringEnabled_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationConfigMonitoringEnabled
)


# Union type for PermittedConversationConfigMonitoringEvents
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigMonitoringEvents = Union[List[ClientEvent], Withheld]
# TypeAdapter for runtime validation of PermittedConversationConfigMonitoringEvents
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigMonitoringEvents_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationConfigMonitoringEvents
)


# Union type for PermittedConversationConfigDtmfInputSettings
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigDtmfInputSettings = Union[DtmfInputConfig, Withheld]
# TypeAdapter for runtime validation of PermittedConversationConfigDtmfInputSettings
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigDtmfInputSettings_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationConfigDtmfInputSettings
)


# Union type for PermittedConversationConfigBackgroundSound
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigBackgroundSound = Union[BackgroundSoundConfig, Withheld]
# TypeAdapter for runtime validation of PermittedConversationConfigBackgroundSound
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigBackgroundSound_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationConfigBackgroundSound
)


# Union type for PermittedConversationConfigSourceAttribution
# Pydantic will attempt to validate against each type in order
PermittedConversationConfigSourceAttribution = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedConversationConfigSourceAttribution
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedConversationConfigSourceAttribution_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedConversationConfigSourceAttribution
)


class PermittedConversationConfig(BaseModel):
    """PermittedConversationConfig

    :param text_only: If enabled audio will not be processed and only text will be used, use to avoid audio pricing., defaults to None
    :type text_only: bool, optional
    :param max_duration_seconds: The maximum duration of a conversation in seconds, defaults to None
    :type max_duration_seconds: PermittedConversationConfigMaxDurationSeconds, optional
    :param max_duration_warning_seconds: How many seconds before the maximum duration the agent tells the user the conversation is about to end. Must be less than max_duration_seconds. Null disables the warning., defaults to None
    :type max_duration_warning_seconds: PermittedConversationConfigMaxDurationWarningSeconds, optional
    :param client_events: The events that will be sent to the client, defaults to None
    :type client_events: PermittedConversationConfigClientEvents, optional
    :param file_input: file_input, defaults to None
    :type file_input: PermittedFileInputConfig, optional
    :param monitoring_enabled: Enable real-time monitoring of conversations via WebSocket, defaults to None
    :type monitoring_enabled: PermittedConversationConfigMonitoringEnabled, optional
    :param monitoring_events: The events that will be sent to monitoring connections., defaults to None
    :type monitoring_events: PermittedConversationConfigMonitoringEvents, optional
    :param dtmf_input_settings: Configure DTMF (keypad) input collection during phone calls, defaults to None
    :type dtmf_input_settings: PermittedConversationConfigDtmfInputSettings, optional
    :param background_sound: Configuration for background sound during conversations., defaults to None
    :type background_sound: PermittedConversationConfigBackgroundSound, optional
    :param source_attribution: When enabled and knowledge base content is present, the LLM is instructed to report which sources it used., defaults to None
    :type source_attribution: PermittedConversationConfigSourceAttribution, optional
    """

    text_only: Optional[bool] = Field(
        default=None,
        description="If enabled audio will not be processed and only text will be used, use to avoid audio pricing.",
    )
    max_duration_seconds: Optional[PermittedConversationConfigMaxDurationSeconds] = (
        Field(
            default=None,
            description="The maximum duration of a conversation in seconds",
        )
    )
    max_duration_warning_seconds: Optional[
        PermittedConversationConfigMaxDurationWarningSeconds
    ] = Field(
        default=None,
        description="How many seconds before the maximum duration the agent tells the user the conversation is about to end. Must be less than max_duration_seconds. Null disables the warning.",
    )
    client_events: Optional[PermittedConversationConfigClientEvents] = Field(
        default=None, description="The events that will be sent to the client"
    )
    file_input: Optional[PermittedFileInputConfig] = Field(default=None)
    monitoring_enabled: Optional[PermittedConversationConfigMonitoringEnabled] = Field(
        default=None,
        description="Enable real-time monitoring of conversations via WebSocket",
    )
    monitoring_events: Optional[PermittedConversationConfigMonitoringEvents] = Field(
        default=None,
        description="The events that will be sent to monitoring connections.",
    )
    dtmf_input_settings: Optional[PermittedConversationConfigDtmfInputSettings] = Field(
        default=None,
        description="Configure DTMF (keypad) input collection during phone calls",
    )
    background_sound: Optional[PermittedConversationConfigBackgroundSound] = Field(
        default=None,
        description="Configuration for background sound during conversations.",
    )
    source_attribution: Optional[PermittedConversationConfigSourceAttribution] = Field(
        default=None,
        description="When enabled and knowledge base content is present, the LLM is instructed to report which sources it used.",
    )
