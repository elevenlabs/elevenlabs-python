import json
from urllib.parse import parse_qs, urlparse

import pytest
import requests

import elevenlabs.net.request_chain.handlers.http_handler as http_handler_module
from elevenlabs.base_client import BaseElevenLabs

BASE_URL = "https://wire-test.example.com"

# Every request-shape test in this module, asserted against the collected count below. pytest
# silently skips a file or function whose name does not match its collection globs, so a green
# run proves nothing on its own -- this makes a dropped test fail the suite instead.
EXPECTED_REQUEST_TESTS = 6


class CapturedRequest:
    """A single outbound request, as the SDK actually serialized it for `requests`."""

    def __init__(self, method, url, kwargs):
        self.method = method
        self.url = url
        self.headers = kwargs.get("headers") or {}
        self.json_body = kwargs.get("json")
        self.data = kwargs.get("data")

    @property
    def path(self):
        return urlparse(self.url).path

    @property
    def query(self):
        return parse_qs(urlparse(self.url).query)

    @property
    def cookie_header(self):
        return self.headers.get("Cookie", "")


class _Transport:
    """Stands in for `requests.request`, recording the call and returning a canned response."""

    def __init__(self, status, body, media_type):
        self._status = status
        self._body = body
        self._media_type = media_type
        self.captured = []

    def __call__(self, method, url, **kwargs):
        self.captured.append(CapturedRequest(method, url, kwargs))
        response = requests.Response()
        response.status_code = self._status
        response.url = url
        response.headers["Content-Type"] = self._media_type
        response._content = (
            json.dumps(self._body).encode("utf-8") if self._body is not None else b""
        )
        return response


@pytest.fixture
def transport(monkeypatch):
    def _install(status, body, media_type="application/json"):
        stub = _Transport(status, body, media_type)
        monkeypatch.setattr(http_handler_module.requests, "request", stub)
        return stub

    return _install


def test_collects_every_generated_request_test(request):
    """
    Guards against pytest silently dropping a generated test from this module.

    Counts what pytest actually COLLECTED from this file, via the session, rather than what the
    module defines: scanning `globals()` would still pass if `python_functions` stopped matching
    these names, since the functions would remain defined either way.
    """
    collected = [
        item
        for item in request.session.items
        if item.nodeid.startswith(
            f"{request.node.fspath.relto(request.config.rootdir)}::"
        )
        and item.name.endswith("_sends_real_wire_request")
    ]
    assert len(collected) == EXPECTED_REQUEST_TESTS


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "speech_engines": [
                {
                    "speech_engine_id": "test-value",
                    "name": "test-value",
                    "voice_id": "test-value",
                    "created_at_unix_secs": 1,
                    "updated_at_unix_secs": 1,
                    "tags": ["test-value"],
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).speech_engine

    result = service.list(
        page_size=100,
        search="test-value",
        sort_direction="asc",
        sort_by="name",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/speech-engine"
    assert captured.query.get("page_size") == ["100"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("sort_direction") == ["asc"]
    assert captured.query.get("sort_by") == ["name"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        201,
        {
            "speech_engine_id": "test-value",
            "name": "test-value",
            "speech_engine": {
                "ws_url": "test-value",
                "request_headers": {"key": "test-value"},
            },
            "asr": {
                "quality": "high",
                "provider": "elevenlabs",
                "user_input_audio_format": "pcm_8000",
                "keywords": ["test-value"],
            },
            "tts": {
                "model_id": "eleven_turbo_v2",
                "voice_id": "test-value",
                "supported_voices": [
                    {
                        "label": "test-value",
                        "voice_id": "test-value",
                        "description": "test-value",
                        "language": "test-value",
                        "stability": 0,
                        "speed": 0.7,
                        "similarity_boost": 0,
                        "clone_strength": 0,
                        "gain_db": -12,
                    }
                ],
                "expressive_mode": True,
                "suggested_audio_tags": [
                    {"tag": "test-value", "description": "test-value"}
                ],
                "agent_output_audio_format": "pcm_8000",
                "optimize_streaming_latency": 0,
                "stability": 0,
                "speed": 0.7,
                "similarity_boost": 0,
                "clone_strength": 0,
                "gain_db": -12,
                "text_normalisation_type": "system_prompt",
                "pronunciation_dictionary_locators": [
                    {
                        "pronunciation_dictionary_id": "test-value",
                        "version_id": "test-value",
                    }
                ],
                "enable_phoneme_tags": True,
                "audio_effects": {
                    "filter_preset_id": "test-value",
                    "distance": 0,
                    "environment_id": "test-value",
                    "background_noise_id": "test-value",
                    "send_level": 0,
                    "pan": -1,
                },
            },
            "turn": {
                "turn_timeout": 1,
                "initial_wait_time": 1,
                "silence_end_call_timeout": 1,
                "turn_eagerness": "patient",
                "spelling_patience": "auto",
                "speculative_turn": True,
                "retranscribe_on_turn_timeout": True,
                "turn_model": "turn_v2",
                "interruption_ignore_terms": ["test-value"],
                "interruption_ignore_term_languages": ["test-value"],
                "merge_with_default_ignore_terms": True,
                "transcribe_on_disabled_interruptions": True,
            },
            "vad": {},
            "conversation": {
                "text_only": True,
                "max_duration_seconds": 1,
                "max_duration_warning_seconds": 1,
                "client_events": ["conversation_initiation_metadata"],
                "file_input": {
                    "enabled": True,
                    "max_files_in_memory": 1,
                    "max_files_per_conversation": 1,
                },
                "monitoring_enabled": True,
                "monitoring_events": ["conversation_initiation_metadata"],
                "dtmf_input_settings": {
                    "dtmf_input_timeout": 0.5,
                    "hash_terminator": True,
                    "redact_input": True,
                },
                "background_sound": {"volume": 0.01, "crossfade_loop": True},
                "source_attribution": True,
            },
            "privacy": {
                "record_voice": True,
                "retention_days": 1,
                "delete_transcript_and_pii": True,
                "delete_audio": True,
                "apply_to_existing_conversations": True,
                "zero_retention_mode": True,
                "conversation_history_redaction": {
                    "enabled": True,
                    "excluded_data_collection_ids": ["test-value"],
                },
                "user_memory": {"enabled": True},
            },
            "call_limits": {
                "agent_concurrency_limit": 1,
                "daily_limit": 1,
                "bursting_enabled": True,
            },
            "auth": {"enable_auth": True},
            "upstream_auth": {
                "issuer": "test-value",
                "keys": [{"kid": "test-value", "pub": "test-value"}],
            },
            "language": "test-value",
            "cascade_timeout_seconds": 1,
            "tags": ["test-value"],
            "overrides": {"first_message": True},
            "metadata": {
                "created_at_unix_secs": 1,
                "updated_at_unix_secs": 1,
                "created_from": "cli",
                "last_updated_from": "cli",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).speech_engine

    result = service.create(
        name="test-value",
        speech_engine={
            "ws_url": "test-value",
            "request_headers": {"key": "test-value"},
        },
        asr={
            "quality": "high",
            "provider": "elevenlabs",
            "user_input_audio_format": "pcm_8000",
            "keywords": ["test-value"],
        },
        tts={
            "model_id": "eleven_turbo_v2",
            "voice_id": "test-value",
            "supported_voices": [
                {
                    "label": "test-value",
                    "voice_id": "test-value",
                    "description": "test-value",
                    "language": "test-value",
                    "model_family": "turbo",
                    "optimize_streaming_latency": 0,
                    "stability": 0,
                    "speed": 0.7,
                    "similarity_boost": 0,
                    "clone_strength": 0,
                    "gain_db": -12,
                }
            ],
            "expressive_mode": True,
            "suggested_audio_tags": [
                {"tag": "test-value", "description": "test-value"}
            ],
            "agent_output_audio_format": "pcm_8000",
            "optimize_streaming_latency": 0,
            "stability": 0,
            "speed": 0.7,
            "similarity_boost": 0,
            "clone_strength": 0,
            "gain_db": -12,
            "text_normalisation_type": "system_prompt",
            "pronunciation_dictionary_locators": [
                {
                    "pronunciation_dictionary_id": "test-value",
                    "version_id": "test-value",
                }
            ],
            "enable_phoneme_tags": True,
            "audio_effects": {
                "filter_preset_id": "test-value",
                "distance": 0,
                "environment_id": "test-value",
                "background_noise_id": "test-value",
                "send_level": 0,
                "pan": -1,
            },
        },
        turn={
            "turn_timeout": 1,
            "initial_wait_time": 1,
            "silence_end_call_timeout": 1,
            "turn_eagerness": "patient",
            "spelling_patience": "auto",
            "speculative_turn": True,
            "retranscribe_on_turn_timeout": True,
            "turn_model": "turn_v2",
            "interruption_ignore_terms": ["test-value"],
            "interruption_ignore_term_languages": ["test-value"],
            "merge_with_default_ignore_terms": True,
            "transcribe_on_disabled_interruptions": True,
        },
        vad={},
        conversation={
            "text_only": True,
            "max_duration_seconds": 1,
            "max_duration_warning_seconds": 1,
            "client_events": ["conversation_initiation_metadata"],
            "file_input": {
                "enabled": True,
                "max_files_in_memory": 1,
                "max_files_per_conversation": 1,
            },
            "monitoring_enabled": True,
            "monitoring_events": ["conversation_initiation_metadata"],
            "dtmf_input_settings": {
                "dtmf_input_timeout": 0.5,
                "hash_terminator": True,
                "redact_input": True,
            },
            "background_sound": {
                "source_type": "preset",
                "source_id": "office2",
                "volume": 0.01,
                "crossfade_loop": True,
            },
            "source_attribution": True,
        },
        privacy={
            "record_voice": True,
            "retention_days": 1,
            "delete_transcript_and_pii": True,
            "delete_audio": True,
            "apply_to_existing_conversations": True,
            "zero_retention_mode": True,
            "conversation_history_redaction": {
                "enabled": True,
                "entities": ["name"],
                "excluded_data_collection_ids": ["test-value"],
            },
            "user_memory": {
                "enabled": True,
                "scale": "minimal",
                "identity_policy": {"rules": [{"verification_method": "unverified"}]},
            },
        },
        call_limits={
            "agent_concurrency_limit": 1,
            "daily_limit": 1,
            "bursting_enabled": True,
        },
        auth={"enable_auth": True},
        language="test-value",
        cascade_timeout_seconds=2,
        tags=["test-value"],
        overrides={"first_message": True},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/speech-engine"
    assert captured.json_body == {
        "name": "test-value",
        "speech_engine": {
            "ws_url": "test-value",
            "request_headers": {"key": "test-value"},
        },
        "asr": {
            "quality": "high",
            "provider": "elevenlabs",
            "user_input_audio_format": "pcm_8000",
            "keywords": ["test-value"],
        },
        "tts": {
            "model_id": "eleven_turbo_v2",
            "voice_id": "test-value",
            "supported_voices": [
                {
                    "label": "test-value",
                    "voice_id": "test-value",
                    "description": "test-value",
                    "language": "test-value",
                    "model_family": "turbo",
                    "optimize_streaming_latency": 0,
                    "stability": 0,
                    "speed": 0.7,
                    "similarity_boost": 0,
                    "clone_strength": 0,
                    "gain_db": -12,
                }
            ],
            "expressive_mode": True,
            "suggested_audio_tags": [
                {"tag": "test-value", "description": "test-value"}
            ],
            "agent_output_audio_format": "pcm_8000",
            "optimize_streaming_latency": 0,
            "stability": 0,
            "speed": 0.7,
            "similarity_boost": 0,
            "clone_strength": 0,
            "gain_db": -12,
            "text_normalisation_type": "system_prompt",
            "pronunciation_dictionary_locators": [
                {
                    "pronunciation_dictionary_id": "test-value",
                    "version_id": "test-value",
                }
            ],
            "enable_phoneme_tags": True,
            "audio_effects": {
                "filter_preset_id": "test-value",
                "distance": 0,
                "environment_id": "test-value",
                "background_noise_id": "test-value",
                "send_level": 0,
                "pan": -1,
            },
        },
        "turn": {
            "turn_timeout": 1,
            "initial_wait_time": 1,
            "silence_end_call_timeout": 1,
            "turn_eagerness": "patient",
            "spelling_patience": "auto",
            "speculative_turn": True,
            "retranscribe_on_turn_timeout": True,
            "turn_model": "turn_v2",
            "interruption_ignore_terms": ["test-value"],
            "interruption_ignore_term_languages": ["test-value"],
            "merge_with_default_ignore_terms": True,
            "transcribe_on_disabled_interruptions": True,
        },
        "vad": {},
        "conversation": {
            "text_only": True,
            "max_duration_seconds": 1,
            "max_duration_warning_seconds": 1,
            "client_events": ["conversation_initiation_metadata"],
            "file_input": {
                "enabled": True,
                "max_files_in_memory": 1,
                "max_files_per_conversation": 1,
            },
            "monitoring_enabled": True,
            "monitoring_events": ["conversation_initiation_metadata"],
            "dtmf_input_settings": {
                "dtmf_input_timeout": 0.5,
                "hash_terminator": True,
                "redact_input": True,
            },
            "background_sound": {
                "source_type": "preset",
                "source_id": "office2",
                "volume": 0.01,
                "crossfade_loop": True,
            },
            "source_attribution": True,
        },
        "privacy": {
            "record_voice": True,
            "retention_days": 1,
            "delete_transcript_and_pii": True,
            "delete_audio": True,
            "apply_to_existing_conversations": True,
            "zero_retention_mode": True,
            "conversation_history_redaction": {
                "enabled": True,
                "entities": ["name"],
                "excluded_data_collection_ids": ["test-value"],
            },
            "user_memory": {
                "enabled": True,
                "scale": "minimal",
                "identity_policy": {"rules": [{"verification_method": "unverified"}]},
            },
        },
        "call_limits": {
            "agent_concurrency_limit": 1,
            "daily_limit": 1,
            "bursting_enabled": True,
        },
        "auth": {"enable_auth": True},
        "language": "test-value",
        "cascade_timeout_seconds": 2,
        "tags": ["test-value"],
        "overrides": {"first_message": True},
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "speech_engine_id": "test-value",
            "name": "test-value",
            "speech_engine": {
                "ws_url": "test-value",
                "request_headers": {"key": "test-value"},
            },
            "asr": {
                "quality": "high",
                "provider": "elevenlabs",
                "user_input_audio_format": "pcm_8000",
                "keywords": ["test-value"],
            },
            "tts": {
                "model_id": "eleven_turbo_v2",
                "voice_id": "test-value",
                "supported_voices": [
                    {
                        "label": "test-value",
                        "voice_id": "test-value",
                        "description": "test-value",
                        "language": "test-value",
                        "stability": 0,
                        "speed": 0.7,
                        "similarity_boost": 0,
                        "clone_strength": 0,
                        "gain_db": -12,
                    }
                ],
                "expressive_mode": True,
                "suggested_audio_tags": [
                    {"tag": "test-value", "description": "test-value"}
                ],
                "agent_output_audio_format": "pcm_8000",
                "optimize_streaming_latency": 0,
                "stability": 0,
                "speed": 0.7,
                "similarity_boost": 0,
                "clone_strength": 0,
                "gain_db": -12,
                "text_normalisation_type": "system_prompt",
                "pronunciation_dictionary_locators": [
                    {
                        "pronunciation_dictionary_id": "test-value",
                        "version_id": "test-value",
                    }
                ],
                "enable_phoneme_tags": True,
                "audio_effects": {
                    "filter_preset_id": "test-value",
                    "distance": 0,
                    "environment_id": "test-value",
                    "background_noise_id": "test-value",
                    "send_level": 0,
                    "pan": -1,
                },
            },
            "turn": {
                "turn_timeout": 1,
                "initial_wait_time": 1,
                "silence_end_call_timeout": 1,
                "turn_eagerness": "patient",
                "spelling_patience": "auto",
                "speculative_turn": True,
                "retranscribe_on_turn_timeout": True,
                "turn_model": "turn_v2",
                "interruption_ignore_terms": ["test-value"],
                "interruption_ignore_term_languages": ["test-value"],
                "merge_with_default_ignore_terms": True,
                "transcribe_on_disabled_interruptions": True,
            },
            "vad": {},
            "conversation": {
                "text_only": True,
                "max_duration_seconds": 1,
                "max_duration_warning_seconds": 1,
                "client_events": ["conversation_initiation_metadata"],
                "file_input": {
                    "enabled": True,
                    "max_files_in_memory": 1,
                    "max_files_per_conversation": 1,
                },
                "monitoring_enabled": True,
                "monitoring_events": ["conversation_initiation_metadata"],
                "dtmf_input_settings": {
                    "dtmf_input_timeout": 0.5,
                    "hash_terminator": True,
                    "redact_input": True,
                },
                "background_sound": {"volume": 0.01, "crossfade_loop": True},
                "source_attribution": True,
            },
            "privacy": {
                "record_voice": True,
                "retention_days": 1,
                "delete_transcript_and_pii": True,
                "delete_audio": True,
                "apply_to_existing_conversations": True,
                "zero_retention_mode": True,
                "conversation_history_redaction": {
                    "enabled": True,
                    "excluded_data_collection_ids": ["test-value"],
                },
                "user_memory": {"enabled": True},
            },
            "call_limits": {
                "agent_concurrency_limit": 1,
                "daily_limit": 1,
                "bursting_enabled": True,
            },
            "auth": {"enable_auth": True},
            "upstream_auth": {
                "issuer": "test-value",
                "keys": [{"kid": "test-value", "pub": "test-value"}],
            },
            "language": "test-value",
            "cascade_timeout_seconds": 1,
            "tags": ["test-value"],
            "overrides": {"first_message": True},
            "metadata": {
                "created_at_unix_secs": 1,
                "updated_at_unix_secs": 1,
                "created_from": "cli",
                "last_updated_from": "cli",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).speech_engine

    result = service.get(speech_engine_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/speech-engine/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "speech_engine_id": "test-value",
            "name": "test-value",
            "speech_engine": {
                "ws_url": "test-value",
                "request_headers": {"key": "test-value"},
            },
            "asr": {
                "quality": "high",
                "provider": "elevenlabs",
                "user_input_audio_format": "pcm_8000",
                "keywords": ["test-value"],
            },
            "tts": {
                "model_id": "eleven_turbo_v2",
                "voice_id": "test-value",
                "supported_voices": [
                    {
                        "label": "test-value",
                        "voice_id": "test-value",
                        "description": "test-value",
                        "language": "test-value",
                        "stability": 0,
                        "speed": 0.7,
                        "similarity_boost": 0,
                        "clone_strength": 0,
                        "gain_db": -12,
                    }
                ],
                "expressive_mode": True,
                "suggested_audio_tags": [
                    {"tag": "test-value", "description": "test-value"}
                ],
                "agent_output_audio_format": "pcm_8000",
                "optimize_streaming_latency": 0,
                "stability": 0,
                "speed": 0.7,
                "similarity_boost": 0,
                "clone_strength": 0,
                "gain_db": -12,
                "text_normalisation_type": "system_prompt",
                "pronunciation_dictionary_locators": [
                    {
                        "pronunciation_dictionary_id": "test-value",
                        "version_id": "test-value",
                    }
                ],
                "enable_phoneme_tags": True,
                "audio_effects": {
                    "filter_preset_id": "test-value",
                    "distance": 0,
                    "environment_id": "test-value",
                    "background_noise_id": "test-value",
                    "send_level": 0,
                    "pan": -1,
                },
            },
            "turn": {
                "turn_timeout": 1,
                "initial_wait_time": 1,
                "silence_end_call_timeout": 1,
                "turn_eagerness": "patient",
                "spelling_patience": "auto",
                "speculative_turn": True,
                "retranscribe_on_turn_timeout": True,
                "turn_model": "turn_v2",
                "interruption_ignore_terms": ["test-value"],
                "interruption_ignore_term_languages": ["test-value"],
                "merge_with_default_ignore_terms": True,
                "transcribe_on_disabled_interruptions": True,
            },
            "vad": {},
            "conversation": {
                "text_only": True,
                "max_duration_seconds": 1,
                "max_duration_warning_seconds": 1,
                "client_events": ["conversation_initiation_metadata"],
                "file_input": {
                    "enabled": True,
                    "max_files_in_memory": 1,
                    "max_files_per_conversation": 1,
                },
                "monitoring_enabled": True,
                "monitoring_events": ["conversation_initiation_metadata"],
                "dtmf_input_settings": {
                    "dtmf_input_timeout": 0.5,
                    "hash_terminator": True,
                    "redact_input": True,
                },
                "background_sound": {"volume": 0.01, "crossfade_loop": True},
                "source_attribution": True,
            },
            "privacy": {
                "record_voice": True,
                "retention_days": 1,
                "delete_transcript_and_pii": True,
                "delete_audio": True,
                "apply_to_existing_conversations": True,
                "zero_retention_mode": True,
                "conversation_history_redaction": {
                    "enabled": True,
                    "excluded_data_collection_ids": ["test-value"],
                },
                "user_memory": {"enabled": True},
            },
            "call_limits": {
                "agent_concurrency_limit": 1,
                "daily_limit": 1,
                "bursting_enabled": True,
            },
            "auth": {"enable_auth": True},
            "upstream_auth": {
                "issuer": "test-value",
                "keys": [{"kid": "test-value", "pub": "test-value"}],
            },
            "language": "test-value",
            "cascade_timeout_seconds": 1,
            "tags": ["test-value"],
            "overrides": {"first_message": True},
            "metadata": {
                "created_at_unix_secs": 1,
                "updated_at_unix_secs": 1,
                "created_from": "cli",
                "last_updated_from": "cli",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).speech_engine

    result = service.update(
        speech_engine_id="test-value",
        name="test-value",
        speech_engine={
            "ws_url": "test-value",
            "request_headers": {"key": "test-value"},
        },
        asr={
            "quality": "high",
            "provider": "elevenlabs",
            "user_input_audio_format": "pcm_8000",
            "keywords": ["test-value"],
        },
        tts={
            "model_id": "eleven_turbo_v2",
            "voice_id": "test-value",
            "supported_voices": [
                {
                    "label": "test-value",
                    "voice_id": "test-value",
                    "description": "test-value",
                    "language": "test-value",
                    "model_family": "turbo",
                    "optimize_streaming_latency": 0,
                    "stability": 0,
                    "speed": 0.7,
                    "similarity_boost": 0,
                    "clone_strength": 0,
                    "gain_db": -12,
                }
            ],
            "expressive_mode": True,
            "suggested_audio_tags": [
                {"tag": "test-value", "description": "test-value"}
            ],
            "agent_output_audio_format": "pcm_8000",
            "optimize_streaming_latency": 0,
            "stability": 0,
            "speed": 0.7,
            "similarity_boost": 0,
            "clone_strength": 0,
            "gain_db": -12,
            "text_normalisation_type": "system_prompt",
            "pronunciation_dictionary_locators": [
                {
                    "pronunciation_dictionary_id": "test-value",
                    "version_id": "test-value",
                }
            ],
            "enable_phoneme_tags": True,
            "audio_effects": {
                "filter_preset_id": "test-value",
                "distance": 0,
                "environment_id": "test-value",
                "background_noise_id": "test-value",
                "send_level": 0,
                "pan": -1,
            },
        },
        turn={
            "turn_timeout": 1,
            "initial_wait_time": 1,
            "silence_end_call_timeout": 1,
            "turn_eagerness": "patient",
            "spelling_patience": "auto",
            "speculative_turn": True,
            "retranscribe_on_turn_timeout": True,
            "turn_model": "turn_v2",
            "interruption_ignore_terms": ["test-value"],
            "interruption_ignore_term_languages": ["test-value"],
            "merge_with_default_ignore_terms": True,
            "transcribe_on_disabled_interruptions": True,
        },
        vad={},
        conversation={
            "text_only": True,
            "max_duration_seconds": 1,
            "max_duration_warning_seconds": 1,
            "client_events": ["conversation_initiation_metadata"],
            "file_input": {
                "enabled": True,
                "max_files_in_memory": 1,
                "max_files_per_conversation": 1,
            },
            "monitoring_enabled": True,
            "monitoring_events": ["conversation_initiation_metadata"],
            "dtmf_input_settings": {
                "dtmf_input_timeout": 0.5,
                "hash_terminator": True,
                "redact_input": True,
            },
            "background_sound": {
                "source_type": "preset",
                "source_id": "office2",
                "volume": 0.01,
                "crossfade_loop": True,
            },
            "source_attribution": True,
        },
        privacy={
            "record_voice": True,
            "retention_days": 1,
            "delete_transcript_and_pii": True,
            "delete_audio": True,
            "apply_to_existing_conversations": True,
            "zero_retention_mode": True,
            "conversation_history_redaction": {
                "enabled": True,
                "entities": ["name"],
                "excluded_data_collection_ids": ["test-value"],
            },
            "user_memory": {
                "enabled": True,
                "scale": "minimal",
                "identity_policy": {"rules": [{"verification_method": "unverified"}]},
            },
        },
        call_limits={
            "agent_concurrency_limit": 1,
            "daily_limit": 1,
            "bursting_enabled": True,
        },
        auth={"enable_auth": True},
        language="test-value",
        cascade_timeout_seconds=2,
        tags=["test-value"],
        overrides={"first_message": True},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/speech-engine/test-value"
    assert captured.json_body == {
        "name": "test-value",
        "speech_engine": {
            "ws_url": "test-value",
            "request_headers": {"key": "test-value"},
        },
        "asr": {
            "quality": "high",
            "provider": "elevenlabs",
            "user_input_audio_format": "pcm_8000",
            "keywords": ["test-value"],
        },
        "tts": {
            "model_id": "eleven_turbo_v2",
            "voice_id": "test-value",
            "supported_voices": [
                {
                    "label": "test-value",
                    "voice_id": "test-value",
                    "description": "test-value",
                    "language": "test-value",
                    "model_family": "turbo",
                    "optimize_streaming_latency": 0,
                    "stability": 0,
                    "speed": 0.7,
                    "similarity_boost": 0,
                    "clone_strength": 0,
                    "gain_db": -12,
                }
            ],
            "expressive_mode": True,
            "suggested_audio_tags": [
                {"tag": "test-value", "description": "test-value"}
            ],
            "agent_output_audio_format": "pcm_8000",
            "optimize_streaming_latency": 0,
            "stability": 0,
            "speed": 0.7,
            "similarity_boost": 0,
            "clone_strength": 0,
            "gain_db": -12,
            "text_normalisation_type": "system_prompt",
            "pronunciation_dictionary_locators": [
                {
                    "pronunciation_dictionary_id": "test-value",
                    "version_id": "test-value",
                }
            ],
            "enable_phoneme_tags": True,
            "audio_effects": {
                "filter_preset_id": "test-value",
                "distance": 0,
                "environment_id": "test-value",
                "background_noise_id": "test-value",
                "send_level": 0,
                "pan": -1,
            },
        },
        "turn": {
            "turn_timeout": 1,
            "initial_wait_time": 1,
            "silence_end_call_timeout": 1,
            "turn_eagerness": "patient",
            "spelling_patience": "auto",
            "speculative_turn": True,
            "retranscribe_on_turn_timeout": True,
            "turn_model": "turn_v2",
            "interruption_ignore_terms": ["test-value"],
            "interruption_ignore_term_languages": ["test-value"],
            "merge_with_default_ignore_terms": True,
            "transcribe_on_disabled_interruptions": True,
        },
        "vad": {},
        "conversation": {
            "text_only": True,
            "max_duration_seconds": 1,
            "max_duration_warning_seconds": 1,
            "client_events": ["conversation_initiation_metadata"],
            "file_input": {
                "enabled": True,
                "max_files_in_memory": 1,
                "max_files_per_conversation": 1,
            },
            "monitoring_enabled": True,
            "monitoring_events": ["conversation_initiation_metadata"],
            "dtmf_input_settings": {
                "dtmf_input_timeout": 0.5,
                "hash_terminator": True,
                "redact_input": True,
            },
            "background_sound": {
                "source_type": "preset",
                "source_id": "office2",
                "volume": 0.01,
                "crossfade_loop": True,
            },
            "source_attribution": True,
        },
        "privacy": {
            "record_voice": True,
            "retention_days": 1,
            "delete_transcript_and_pii": True,
            "delete_audio": True,
            "apply_to_existing_conversations": True,
            "zero_retention_mode": True,
            "conversation_history_redaction": {
                "enabled": True,
                "entities": ["name"],
                "excluded_data_collection_ids": ["test-value"],
            },
            "user_memory": {
                "enabled": True,
                "scale": "minimal",
                "identity_policy": {"rules": [{"verification_method": "unverified"}]},
            },
        },
        "call_limits": {
            "agent_concurrency_limit": 1,
            "daily_limit": 1,
            "bursting_enabled": True,
        },
        "auth": {"enable_auth": True},
        "language": "test-value",
        "cascade_timeout_seconds": 2,
        "tags": ["test-value"],
        "overrides": {"first_message": True},
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(204, None, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).speech_engine

    service.delete(speech_engine_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/speech-engine/test-value"


def test_duplicate_sends_real_wire_request(transport):
    stub = transport(
        201,
        {
            "speech_engine_id": "test-value",
            "name": "test-value",
            "speech_engine": {
                "ws_url": "test-value",
                "request_headers": {"key": "test-value"},
            },
            "asr": {
                "quality": "high",
                "provider": "elevenlabs",
                "user_input_audio_format": "pcm_8000",
                "keywords": ["test-value"],
            },
            "tts": {
                "model_id": "eleven_turbo_v2",
                "voice_id": "test-value",
                "supported_voices": [
                    {
                        "label": "test-value",
                        "voice_id": "test-value",
                        "description": "test-value",
                        "language": "test-value",
                        "stability": 0,
                        "speed": 0.7,
                        "similarity_boost": 0,
                        "clone_strength": 0,
                        "gain_db": -12,
                    }
                ],
                "expressive_mode": True,
                "suggested_audio_tags": [
                    {"tag": "test-value", "description": "test-value"}
                ],
                "agent_output_audio_format": "pcm_8000",
                "optimize_streaming_latency": 0,
                "stability": 0,
                "speed": 0.7,
                "similarity_boost": 0,
                "clone_strength": 0,
                "gain_db": -12,
                "text_normalisation_type": "system_prompt",
                "pronunciation_dictionary_locators": [
                    {
                        "pronunciation_dictionary_id": "test-value",
                        "version_id": "test-value",
                    }
                ],
                "enable_phoneme_tags": True,
                "audio_effects": {
                    "filter_preset_id": "test-value",
                    "distance": 0,
                    "environment_id": "test-value",
                    "background_noise_id": "test-value",
                    "send_level": 0,
                    "pan": -1,
                },
            },
            "turn": {
                "turn_timeout": 1,
                "initial_wait_time": 1,
                "silence_end_call_timeout": 1,
                "turn_eagerness": "patient",
                "spelling_patience": "auto",
                "speculative_turn": True,
                "retranscribe_on_turn_timeout": True,
                "turn_model": "turn_v2",
                "interruption_ignore_terms": ["test-value"],
                "interruption_ignore_term_languages": ["test-value"],
                "merge_with_default_ignore_terms": True,
                "transcribe_on_disabled_interruptions": True,
            },
            "vad": {},
            "conversation": {
                "text_only": True,
                "max_duration_seconds": 1,
                "max_duration_warning_seconds": 1,
                "client_events": ["conversation_initiation_metadata"],
                "file_input": {
                    "enabled": True,
                    "max_files_in_memory": 1,
                    "max_files_per_conversation": 1,
                },
                "monitoring_enabled": True,
                "monitoring_events": ["conversation_initiation_metadata"],
                "dtmf_input_settings": {
                    "dtmf_input_timeout": 0.5,
                    "hash_terminator": True,
                    "redact_input": True,
                },
                "background_sound": {"volume": 0.01, "crossfade_loop": True},
                "source_attribution": True,
            },
            "privacy": {
                "record_voice": True,
                "retention_days": 1,
                "delete_transcript_and_pii": True,
                "delete_audio": True,
                "apply_to_existing_conversations": True,
                "zero_retention_mode": True,
                "conversation_history_redaction": {
                    "enabled": True,
                    "excluded_data_collection_ids": ["test-value"],
                },
                "user_memory": {"enabled": True},
            },
            "call_limits": {
                "agent_concurrency_limit": 1,
                "daily_limit": 1,
                "bursting_enabled": True,
            },
            "auth": {"enable_auth": True},
            "upstream_auth": {
                "issuer": "test-value",
                "keys": [{"kid": "test-value", "pub": "test-value"}],
            },
            "language": "test-value",
            "cascade_timeout_seconds": 1,
            "tags": ["test-value"],
            "overrides": {"first_message": True},
            "metadata": {
                "created_at_unix_secs": 1,
                "updated_at_unix_secs": 1,
                "created_from": "cli",
                "last_updated_from": "cli",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).speech_engine

    result = service.duplicate(
        speech_engine_id="test-value", request={"name": "test-value"}
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/speech-engine/test-value/duplicate"
    assert captured.json_body == {"name": "test-value"}
    assert result is not None
