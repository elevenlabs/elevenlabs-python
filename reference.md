# Reference

## HistoryClient

<details><summary><code>client.history.list(...)</code></summary>

`GET /v1/history`

Get generated items

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ListSortDirection, Source

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.history.list(
    page_size=100,
    start_after_history_item_id="start_after_history_item_id",
    voice_id="voice_id",
    model_id="model_id",
    date_before_unix=8,
    date_after_unix=2,
    sort_direction="asc",
    search="search",
    source="TTS",
    sources=[
        "TTS"
    ],
)
```

**Parameters:**

- `page_size`
- `start_after_history_item_id`
- `voice_id`
- `model_id`
- `date_before_unix`
- `date_after_unix`
- `sort_direction`
- `search`
- `source`
- `sources`

</details>

<details><summary><code>client.history.get(...)</code></summary>

`GET /v1/history/{history_item_id}`

Get history item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.history.get(
    history_item_id="VW7YKqPnjY4h39yTbx2L",
)
```

**Parameters:**

- `history_item_id` (required)

</details>

<details><summary><code>client.history.delete(...)</code></summary>

`DELETE /v1/history/{history_item_id}`

Delete history item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.history.delete(
    history_item_id="VW7YKqPnjY4h39yTbx2L",
)
```

**Parameters:**

- `history_item_id` (required)

</details>

<details><summary><code>client.history.get_audio(...)</code></summary>

`GET /v1/history/{history_item_id}/audio`

Get audio from history item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.history.get_audio(
    history_item_id="VW7YKqPnjY4h39yTbx2L",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `history_item_id` (required)

</details>

<details><summary><code>client.history.download(...)</code></summary>

`POST /v1/history/download`

Download history items

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.history.download(
    history_item_ids=[
        "history_item_ids"
    ],
)
for chunk in response:
    print(chunk)
```

</details>

## TextToSoundEffectsClient

<details><summary><code>client.text_to_sound_effects.convert(...)</code></summary>

`POST /v1/sound-generation`

Create sound effect

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutputFormatOfTheGeneratedAudio1

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.text_to_sound_effects.convert(
    output_format="alaw_8000",
    enable_logging=True,
    text="Spacious braam suitable for high-impact movie trailer moments",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

## AudioIsolationClient

<details><summary><code>client.audio_isolation.convert(...)</code></summary>

`POST /v1/audio-isolation`

Audio isolation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.audio_isolation.convert(
    audio="audio",
)
for chunk in response:
    print(chunk)
```

</details>

<details><summary><code>client.audio_isolation.list(...)</code></summary>

`GET /v1/audio-isolation/history`

Get Audio Isolation History

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.audio_isolation.list(
    page_size=100,
    page=1,
    search="search",
)
```

**Parameters:**

- `page_size`
- `page`
- `search`

</details>

<details><summary><code>client.audio_isolation.delete(...)</code></summary>

`DELETE /v1/audio-isolation/history/{history_item_id}`

Delete Audio Isolation History Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.audio_isolation.delete(
    history_item_id="history_item_id",
)
```

**Parameters:**

- `history_item_id` (required)

</details>

<details><summary><code>client.audio_isolation.stream(...)</code></summary>

`POST /v1/audio-isolation/stream`

Audio isolation stream

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.audio_isolation.stream(
    audio="audio",
)
for chunk in response:
    print(chunk)
```

</details>

## AudioEffectsClient

<details><summary><code>client.audio_effects.get_catalog(...)</code></summary>

`GET /v1/audio-effects/catalog`

Get Audio Effects Catalog

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.audio_effects.get_catalog()
```

</details>

## SamplesClient

<details><summary><code>client.samples.delete(...)</code></summary>

`DELETE /v1/voices/{voice_id}/samples/{sample_id}`

Delete voice sample

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.samples.delete(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    sample_id="VW7YKqPnjY4h39yTbx2L",
)
```

**Parameters:**

- `voice_id` (required)
- `sample_id` (required)

</details>

<details><summary><code>client.voices.pvc.samples.create(...)</code></summary>

`POST /v1/voices/pvc/{voice_id}/samples`

Add Samples To Pvc Voice

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.samples.create(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    files=[
        "files"
    ],
    remove_background_noise=True,
)
```

**Parameters:**

- `voice_id` (required)

</details>

<details><summary><code>client.voices.pvc.samples.update(...)</code></summary>

`POST /v1/voices/pvc/{voice_id}/samples/{sample_id}`

Update Pvc Voice Sample

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.samples.update(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    sample_id="VW7YKqPnjY4h39yTbx2L",
    remove_background_noise=True,
)
```

**Parameters:**

- `voice_id` (required)
- `sample_id` (required)

</details>

<details><summary><code>client.voices.pvc.samples.delete(...)</code></summary>

`DELETE /v1/voices/pvc/{voice_id}/samples/{sample_id}`

Delete Pvc Voice Sample

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.samples.delete(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    sample_id="VW7YKqPnjY4h39yTbx2L",
)
```

**Parameters:**

- `voice_id` (required)
- `sample_id` (required)

</details>

## AudioClient

<details><summary><code>client.voices.samples.audio.get(...)</code></summary>

`GET /v1/voices/{voice_id}/samples/{sample_id}/audio`

Get audio from sample

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.voices.samples.audio.get(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    sample_id="VW7YKqPnjY4h39yTbx2L",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `voice_id` (required)
- `sample_id` (required)

</details>

<details><summary><code>client.dubbing.audio.get(...)</code></summary>

`GET /v1/dubbing/{dubbing_id}/audio/{language_code}`

Get dubbed audio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.dubbing.audio.get(
    dubbing_id="dubbing_id",
    language_code="language_code",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `dubbing_id` (required)
- `language_code` (required)

</details>

<details><summary><code>client.agents.conversations.audio.get(...)</code></summary>

`GET /v1/convai/conversations/{conversation_id}/audio`

Get Conversation Audio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.agents.conversations.audio.get(
    conversation_id="21m00Tcm4TlvDq8ikWAM",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `conversation_id` (required)

</details>

<details><summary><code>client.voices.pvc.samples.audio.get(...)</code></summary>

`GET /v1/voices/pvc/{voice_id}/samples/{sample_id}/audio`

Retrieve Voice Sample Audio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.samples.audio.get(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    sample_id="VW7YKqPnjY4h39yTbx2L",
    remove_background_noise=True,
)
```

**Parameters:**

- `voice_id` (required)
- `sample_id` (required)
- `remove_background_noise`

</details>

<details><summary><code>client.voices.pvc.samples.speakers.audio.get(...)</code></summary>

`GET /v1/voices/pvc/{voice_id}/samples/{sample_id}/speakers/{speaker_id}/audio`

Retrieve Separated Speaker Audio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.samples.speakers.audio.get(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    sample_id="VW7YKqPnjY4h39yTbx2L",
    speaker_id="VW7YKqPnjY4h39yTbx2L",
)
```

**Parameters:**

- `voice_id` (required)
- `sample_id` (required)
- `speaker_id` (required)

</details>

## TextToSpeechClient

<details><summary><code>client.text_to_speech.convert(...)</code></summary>

`POST /v1/text-to-speech/{voice_id}`

Create speech

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutputFormatOfTheGeneratedAudio2

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.text_to_speech.convert(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    enable_logging=True,
    optimize_streaming_latency=10,
    output_format="mp3_44100_128",
    text="The first move is what sets everything in motion.",
    model_id="eleven_multilingual_v2",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `voice_id` (required)
- `enable_logging`
- `optimize_streaming_latency`
- `output_format`

</details>

<details><summary><code>client.text_to_speech.convert_with_timestamps(...)</code></summary>

`POST /v1/text-to-speech/{voice_id}/with-timestamps`

Create speech with timing

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutputFormatOfTheGeneratedAudio3

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.text_to_speech.convert_with_timestamps(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    enable_logging=True,
    optimize_streaming_latency=6,
    output_format="alaw_8000",
    text="This is a test for the API of ElevenLabs.",
    model_id="eleven_multilingual_v2",
)
```

**Parameters:**

- `voice_id` (required)
- `enable_logging`
- `optimize_streaming_latency`
- `output_format`

</details>

<details><summary><code>client.text_to_speech.stream(...)</code></summary>

`POST /v1/text-to-speech/{voice_id}/stream`

Stream speech

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutputFormatOfTheGeneratedAudio4

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.text_to_speech.stream(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    enable_logging=True,
    optimize_streaming_latency=0,
    output_format="mp3_44100_128",
    text="The first move is what sets everything in motion.",
    model_id="eleven_multilingual_v2",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `voice_id` (required)
- `enable_logging`
- `optimize_streaming_latency`
- `output_format`

</details>

<details><summary><code>client.text_to_speech.stream_with_timestamps(...)</code></summary>

`POST /v1/text-to-speech/{voice_id}/stream/with-timestamps`

Stream speech with timing

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import StreamWithTimestampsOutputFormat

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.text_to_speech.stream_with_timestamps(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    enable_logging=True,
    optimize_streaming_latency=8,
    output_format="mp3_44100_128",
    text="The first move is what sets everything in motion.",
    model_id="eleven_multilingual_v2",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `voice_id` (required)
- `enable_logging`
- `optimize_streaming_latency`
- `output_format`

</details>

<details><summary><code>client.flows.text_to_speech.list(...)</code></summary>

`GET /v1/flows/text-to-speech`

List Speech Generations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ListStatusQueryParameter1

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.text_to_speech.list(
    cursor="cursor",
    page_size=30,
    status="pending",
    model_id="model_id",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `status`
- `model_id`

</details>

<details><summary><code>client.flows.text_to_speech.create(...)</code></summary>

`POST /v1/flows/text-to-speech`

Create Speech Generation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ElevenFlashV25Request

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.text_to_speech.create(
    request=ElevenFlashV25Request(
        text="The first move is what sets everything in motion.",
        voice="JBFqnCBsd6RMkjVDRZzb",
        model_id="eleven_flash_v2_5"
    ),
)
```

</details>

<details><summary><code>client.flows.text_to_speech.get(...)</code></summary>

`GET /v1/flows/text-to-speech/{generation_id}`

Get Speech Generation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.text_to_speech.get(
    generation_id="generation_id",
)
```

**Parameters:**

- `generation_id` (required)

</details>

## TextToDialogueClient

<details><summary><code>client.text_to_dialogue.convert(...)</code></summary>

`POST /v1/text-to-dialogue`

Create dialogue

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutputFormatOfTheGeneratedAudio5

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.text_to_dialogue.convert(
    output_format="alaw_8000",
    enable_logging=True,
    inputs=[
        {
            "text": "[giggling] Knock knock",
            "voice_id": "JBFqnCBsd6RMkjVDRZzb"
        },
        {
            "text": "[curious] Who is there?",
            "voice_id": "Aw4FAjKCGjjNkVhN1Xmq"
        }
    ],
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

<details><summary><code>client.text_to_dialogue.stream(...)</code></summary>

`POST /v1/text-to-dialogue/stream`

Stream dialogue

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AllowedOutputFormats

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.text_to_dialogue.stream(
    output_format="mp3_22050_32",
    enable_logging=True,
    inputs=[
        {
            "text": "[giggling] Knock knock",
            "voice_id": "JBFqnCBsd6RMkjVDRZzb"
        },
        {
            "text": "[curious] Who is there?",
            "voice_id": "Aw4FAjKCGjjNkVhN1Xmq"
        }
    ],
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

<details><summary><code>client.text_to_dialogue.stream_with_timestamps(...)</code></summary>

`POST /v1/text-to-dialogue/stream/with-timestamps`

Text To Dialogue Streaming With Timestamps

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AllowedOutputFormats

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.text_to_dialogue.stream_with_timestamps(
    output_format="mp3_22050_32",
    enable_logging=True,
    inputs=[
        {
            "text": "text",
            "voice_id": "voice_id"
        }
    ],
    model_id="eleven_v3",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

<details><summary><code>client.text_to_dialogue.convert_with_timestamps(...)</code></summary>

`POST /v1/text-to-dialogue/with-timestamps`

Text To Dialogue With Timestamps

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutputFormatOfTheGeneratedAudio6

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.text_to_dialogue.convert_with_timestamps(
    output_format="alaw_8000",
    enable_logging=True,
    inputs=[
        {
            "text": "text",
            "voice_id": "voice_id"
        }
    ],
    model_id="eleven_v3",
)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

## SpeechToSpeechClient

<details><summary><code>client.speech_to_speech.convert(...)</code></summary>

`POST /v1/voice-changer/{voice_id}`

Voice changer

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutputFormatOfTheGeneratedAudio7

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.speech_to_speech.convert(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    enable_logging=True,
    optimize_streaming_latency=4,
    output_format="mp3_44100_128",
    audio="audio",
    model_id="eleven_multilingual_sts_v2",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `voice_id` (required)
- `enable_logging`
- `optimize_streaming_latency`
- `output_format`

</details>

<details><summary><code>client.speech_to_speech.stream(...)</code></summary>

`POST /v1/voice-changer/{voice_id}/stream`

Voice changer stream

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutputFormatOfTheGeneratedAudio8

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.speech_to_speech.stream(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    enable_logging=True,
    optimize_streaming_latency=0,
    output_format="mp3_44100_128",
    audio="audio",
    model_id="eleven_multilingual_sts_v2",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `voice_id` (required)
- `enable_logging`
- `optimize_streaming_latency`
- `output_format`

</details>

## TextToVoiceClient

<details><summary><code>client.text_to_voice.create(...)</code></summary>

`POST /v1/text-to-voice`

Create A New Voice From Voice Preview

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.text_to_voice.create(
    voice_name="Sassy squeaky mouse",
    voice_description="A sassy squeaky mouse",
    generated_voice_id="37HceQefKmEi3bGovXjL",
)
```

</details>

<details><summary><code>client.text_to_voice.design(...)</code></summary>

`POST /v1/text-to-voice/design`

Design A Voice.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AllowedOutputFormats

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.text_to_voice.design(
    output_format="mp3_22050_32",
    voice_description="A sassy squeaky mouse",
    loudness=0.5,
    guidance_scale=5,
    stream_previews=True,
    should_enhance=True,
)
```

**Parameters:**

- `output_format`

</details>

<details><summary><code>client.text_to_voice.remix(...)</code></summary>

`POST /v1/text-to-voice/{voice_id}/remix`

Remix A Voice.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AllowedOutputFormats

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.text_to_voice.remix(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    output_format="mp3_22050_32",
    voice_description="Make the voice have a higher pitch.",
    loudness=0.5,
    guidance_scale=5,
    stream_previews=True,
)
```

**Parameters:**

- `voice_id` (required)
- `output_format`

</details>

## PreviewClient

<details><summary><code>client.text_to_voice.preview.stream(...)</code></summary>

`GET /v1/text-to-voice/{generated_voice_id}/stream`

Text To Voice Preview Streaming

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.text_to_voice.preview.stream(
    generated_voice_id="37HceQefKmEi3bGovXjL",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `generated_voice_id` (required)

</details>

## UserClient

<details><summary><code>client.user.get(...)</code></summary>

`GET /v1/user`

Get user

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.user.get(
    include_picture=True,
)
```

**Parameters:**

- `include_picture`

</details>

## SubscriptionClient

<details><summary><code>client.user.subscription.get(...)</code></summary>

`GET /v1/user/subscription`

Get user subscription

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.user.subscription.get()
```

</details>

## CollectionsClient

<details><summary><code>client.voices.collections.list(...)</code></summary>

`GET /v1/voices/collections`

List Voice Collections

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.collections.list()
```

</details>

<details><summary><code>client.voices.collections.create(...)</code></summary>

`POST /v1/voices/collections`

Create Voice Collection

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.collections.create(
    title="title",
    icon="icon",
)
```

</details>

<details><summary><code>client.voices.collections.get(...)</code></summary>

`GET /v1/voices/collections/{collection_id}`

Get Voice Collection

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.collections.get(
    collection_id="collection_id",
)
```

**Parameters:**

- `collection_id` (required)

</details>

<details><summary><code>client.voices.collections.update(...)</code></summary>

`PATCH /v1/voices/collections/{collection_id}`

Update Voice Collection

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.collections.update(
    collection_id="collection_id",
)
```

**Parameters:**

- `collection_id` (required)

</details>

<details><summary><code>client.voices.collections.delete(...)</code></summary>

`DELETE /v1/voices/collections/{collection_id}`

Delete Voice Collection

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.collections.delete(
    collection_id="collection_id",
)
```

**Parameters:**

- `collection_id` (required)

</details>

<details><summary><code>client.voices.collections.add_voice(...)</code></summary>

`POST /v1/voices/collections/{collection_id}/voice/{voice_id}`

Add Voice To Collection

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.collections.add_voice(
    collection_id="collection_id",
    voice_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `collection_id` (required)
- `voice_id` (required)

</details>

<details><summary><code>client.voices.collections.remove_voice(...)</code></summary>

`DELETE /v1/voices/collections/{collection_id}/voice/{voice_id}`

Remove Voice From Collection

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.collections.remove_voice(
    collection_id="collection_id",
    voice_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `collection_id` (required)
- `voice_id` (required)

</details>

## SettingsClient

<details><summary><code>client.voices.settings.get_default(...)</code></summary>

`GET /v1/voices/settings/default`

Get default voice settings

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.settings.get_default()
```

</details>

<details><summary><code>client.voices.settings.get(...)</code></summary>

`GET /v1/voices/{voice_id}/settings`

Get voice settings

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.settings.get(
    voice_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `voice_id` (required)

</details>

<details><summary><code>client.voices.settings.update(...)</code></summary>

`POST /v1/voices/{voice_id}/settings/edit`

Edit voice settings

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import VoiceSettings

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.settings.update(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    request=VoiceSettings(
        stability=1,
        use_speaker_boost=True,
        similarity_boost=1,
        style=0,
        speed=1
    ),
)
```

**Parameters:**

- `voice_id` (required)

</details>

<details><summary><code>client.agents.settings.get(...)</code></summary>

`GET /v1/convai/settings`

Get Convai Settings

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.settings.get()
```

</details>

<details><summary><code>client.agents.settings.update(...)</code></summary>

`PATCH /v1/convai/settings`

Update Convai Settings

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.settings.update()
```

</details>

<details><summary><code>client.agents.dashboard.settings.get(...)</code></summary>

`GET /v1/convai/settings/dashboard`

Get Convai Dashboard Settings

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.dashboard.settings.get()
```

</details>

<details><summary><code>client.agents.dashboard.settings.update(...)</code></summary>

`PATCH /v1/convai/settings/dashboard`

Update Convai Dashboard Settings

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.dashboard.settings.update()
```

</details>

## AccentsClient

<details><summary><code>client.voices.accents.get(...)</code></summary>

`GET /v1/voices/accents`

Get Voice Accents

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.accents.get(
    language="language",
    model_id="model_id",
)
```

**Parameters:**

- `language`
- `model_id`

</details>

## VoicesClient

<details><summary><code>client.voices.get(...)</code></summary>

`GET /v1/voices/{voice_id}`

Get voice

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.get(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    with_settings=True,
)
```

**Parameters:**

- `voice_id` (required)
- `with_settings`

</details>

<details><summary><code>client.voices.delete(...)</code></summary>

`DELETE /v1/voices/{voice_id}`

Delete voice

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.delete(
    voice_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `voice_id` (required)

</details>

<details><summary><code>client.voices.update(...)</code></summary>

`POST /v1/voices/{voice_id}/edit`

Edit voice

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.update(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    name="John Smith",
    remove_background_noise=True,
)
```

**Parameters:**

- `voice_id` (required)

</details>

<details><summary><code>client.voices.search(...)</code></summary>

`GET /v2/voices`

List voices

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.search(
    next_page_token="next_page_token",
    page_size=10,
    search="search",
    sort="sort",
    sort_direction="sort_direction",
    voice_type="voice_type",
    category="category",
    fine_tuning_state="fine_tuning_state",
    collection_id="collection_id",
    gender="gender",
    age="age",
    language=[
        "language"
    ],
    accent="accent",
    use_cases=[
        "use_cases"
    ],
    min_notice_period_days=3,
    include_custom_rates=True,
    include_live_moderated=False,
    high_quality=True,
    include_total_count=True,
    voice_ids=[
        "voice_ids"
    ],
)
```

**Parameters:**

- `next_page_token`
- `page_size`
- `search`
- `sort`
- `sort_direction`
- `voice_type`
- `category`
- `fine_tuning_state`
- `collection_id`
- `gender`
- `age`
- `language`
- `accent`
- `use_cases`
- `min_notice_period_days`
- `include_custom_rates`
- `include_live_moderated`
- `high_quality`
- `include_total_count`
- `voice_ids`

</details>

<details><summary><code>client.voices.replicate_to_isolated_environment(...)</code></summary>

`POST /v1/voices/{voice_id}/replicate-to-isolated-environment`

Replicate Voice To Isolated Environment

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.replicate_to_isolated_environment(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    target_workspace_id="target_workspace_id",
)
```

**Parameters:**

- `voice_id` (required)

</details>

<details><summary><code>client.voices.share(...)</code></summary>

`POST /v1/voices/add/{public_user_id}/{voice_id}`

Add shared voice

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.share(
    public_user_id="63e06b7e7cafdc46be4d2e0b3f045940231ae058d508589653d74d1265a574ca",
    voice_id="21m00Tcm4TlvDq8ikWAM",
    new_name="John Smith",
)
```

**Parameters:**

- `public_user_id` (required)
- `voice_id` (required)

</details>

<details><summary><code>client.voices.find_similar_voices(...)</code></summary>

`POST /v1/similar-voices`

List similar voices

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import FindSimilarVoicesCategory

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.find_similar_voices(
    category="professional",
    gender="gender",
    age="age",
    use_cases=[
        "use_cases"
    ],
    min_notice_period_days=3,
    include_custom_rates=False,
    include_live_moderated=False,
    owner_id="owner_id",
)
```

**Parameters:**

- `category`
- `gender`
- `age`
- `use_cases`
- `min_notice_period_days`
- `include_custom_rates`
- `include_live_moderated`
- `owner_id`

</details>

<details><summary><code>client.voices.get_shared(...)</code></summary>

`GET /v1/shared-voices`

Get shared voices

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import GetSharedCategory, GetSharedSort

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.get_shared(
    page_size=30,
    category="professional",
    gender="gender",
    age="age",
    accent="accent",
    language="language",
    locale="locale",
    search="search",
    use_cases=[
        "use_cases"
    ],
    descriptives=[
        "descriptives"
    ],
    featured=True,
    min_notice_period_days=0,
    include_custom_rates=True,
    include_live_moderated=False,
    reader_app_enabled=True,
    owner_id="owner_id",
    sort="created_date",
    page=2,
)
```

**Parameters:**

- `page_size`
- `category`
- `gender`
- `age`
- `accent`
- `language`
- `locale`
- `search`
- `use_cases`
- `descriptives`
- `featured`
- `min_notice_period_days`
- `include_custom_rates`
- `include_live_moderated`
- `reader_app_enabled`
- `owner_id`
- `sort`
- `page`

</details>

## IvcClient

<details><summary><code>client.voices.ivc.create(...)</code></summary>

`POST /v1/voices/add`

Create voice clone

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.ivc.create(
    name="John Smith",
    files=[
        "files"
    ],
    remove_background_noise=True,
)
```

</details>

## StudioClient

<details><summary><code>client.studio.create_podcast(...)</code></summary>

`POST /v1/studio/podcasts`

Create Podcast

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.create_podcast(
    safety_identifier="safety-identifier",
    model_id="eleven_multilingual_v2",
    mode={
        "type": "conversation",
        "conversation": {
            "host_voice_id": "host_voice_id",
            "guest_voice_id": "guest_voice_id"
        }
    },
    source={
        "type": "text",
        "text": "text"
    },
)
```

**Parameters:**

- `safety_identifier`

</details>

## PronunciationDictionariesClient

<details><summary><code>client.studio.projects.pronunciation_dictionaries.create(...)</code></summary>

`POST /v1/studio/projects/{project_id}/pronunciation-dictionaries`

Create Pronunciation Dictionaries

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.pronunciation_dictionaries.create(
    project_id="21m00Tcm4TlvDq8ikWAM",
    pronunciation_dictionary_locators=[
        {
            "pronunciation_dictionary_id": "pronunciation_dictionary_id"
        }
    ],
    invalidate_affected_text=True,
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.pronunciation_dictionaries.create_from_file(...)</code></summary>

`POST /v1/pronunciation-dictionaries/add-from-file`

Create a pronunciation dictionary from a file

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.pronunciation_dictionaries.create_from_file(
    name="My Dictionary",
)
```

</details>

<details><summary><code>client.pronunciation_dictionaries.create_from_rules(...)</code></summary>

`POST /v1/pronunciation-dictionaries/add-from-rules`

Create a pronunciation dictionary from rules

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.pronunciation_dictionaries.create_from_rules(
    rules=[
        {
            "string_to_replace": "string_to_replace",
            "type": "alias",
            "alias": "alias"
        }
    ],
    name="My Dictionary",
)
```

</details>

<details><summary><code>client.pronunciation_dictionaries.get(...)</code></summary>

`GET /v1/pronunciation-dictionaries/{pronunciation_dictionary_id}`

Get pronunciation dictionary

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.pronunciation_dictionaries.get(
    pronunciation_dictionary_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `pronunciation_dictionary_id` (required)

</details>

<details><summary><code>client.pronunciation_dictionaries.update(...)</code></summary>

`PATCH /v1/pronunciation-dictionaries/{pronunciation_dictionary_id}`

Update Pronunciation Dictionary

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.pronunciation_dictionaries.update(
    pronunciation_dictionary_id="21m00Tcm4TlvDq8ikWAM",
    archived=True,
    name="My Dictionary",
)
```

**Parameters:**

- `pronunciation_dictionary_id` (required)

</details>

<details><summary><code>client.pronunciation_dictionaries.download(...)</code></summary>

`GET /v1/pronunciation-dictionaries/{dictionary_id}/{version_id}/download`

Get pronunciation dictionary by version

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.pronunciation_dictionaries.download(
    dictionary_id="21m00Tcm4TlvDq8ikWAM",
    version_id="BdF0s0aZ3oFoKnDYdTox",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `dictionary_id` (required)
- `version_id` (required)

</details>

<details><summary><code>client.pronunciation_dictionaries.list(...)</code></summary>

`GET /v1/pronunciation-dictionaries`

List pronunciation dictionaries

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import Sort

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.pronunciation_dictionaries.list(
    cursor="cursor",
    page_size=30,
    sort="creation_time_unix",
    sort_direction="sort_direction",
    include_archived=False,
)
```

**Parameters:**

- `cursor`
- `page_size`
- `sort`
- `sort_direction`
- `include_archived`

</details>

## ProjectsClient

<details><summary><code>client.studio.projects.list(...)</code></summary>

`GET /v1/studio/projects`

List Studio Projects

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.list()
```

</details>

<details><summary><code>client.studio.projects.create(...)</code></summary>

`POST /v1/studio/projects`

Create Studio Project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.create(
    name="Project 1",
    from_content_json="[{\"name\": \"Chapter A\", \"blocks\": [{\"sub_type\": \"p\", \"nodes\": [{\"voice_id\": \"6lCwbsX1yVjD49QmpkT0\", \"text\": \"A\", \"type\": \"tts_node\"}, {\"voice_id\": \"6lCwbsX1yVjD49QmpkT1\", \"text\": \"B\", \"type\": \"tts_node\"}]}, {\"sub_type\": \"h1\", \"nodes\": [{\"voice_id\": \"6lCwbsX1yVjD49QmpkT0\", \"text\": \"C\", \"type\": \"tts_node\"}, {\"voice_id\": \"6lCwbsX1yVjD49QmpkT1\", \"text\": \"D\", \"type\": \"tts_node\"}]}]}, {\"name\": \"Chapter B\", \"blocks\": [{\"sub_type\": \"p\", \"nodes\": [{\"voice_id\": \"6lCwbsX1yVjD49QmpkT0\", \"text\": \"E\", \"type\": \"tts_node\"}, {\"voice_id\": \"6lCwbsX1yVjD49QmpkT1\", \"text\": \"F\", \"type\": \"tts_node\"}]}, {\"sub_type\": \"h2\", \"nodes\": [{\"voice_id\": \"6lCwbsX1yVjD49QmpkT0\", \"text\": \"G\", \"type\": \"tts_node\"}, {\"voice_id\": \"6lCwbsX1yVjD49QmpkT1\", \"text\": \"H\", \"type\": \"tts_node\"}]}]}]",
    acx_volume_normalization=True,
    volume_normalization=False,
)
```

</details>

<details><summary><code>client.studio.projects.get(...)</code></summary>

`GET /v1/studio/projects/{project_id}`

Get Studio Project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.get(
    project_id="21m00Tcm4TlvDq8ikWAM",
    share_id="share_id",
)
```

**Parameters:**

- `project_id` (required)
- `share_id`

</details>

<details><summary><code>client.studio.projects.update(...)</code></summary>

`POST /v1/studio/projects/{project_id}`

Update Studio Project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.update(
    project_id="21m00Tcm4TlvDq8ikWAM",
    name="Project 1",
    default_title_voice_id="21m00Tcm4TlvDq8ikWAM",
    default_paragraph_voice_id="21m00Tcm4TlvDq8ikWAM",
    volume_normalization=False,
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.studio.projects.delete(...)</code></summary>

`DELETE /v1/studio/projects/{project_id}`

Delete Studio Project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.delete(
    project_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.studio.projects.convert(...)</code></summary>

`POST /v1/studio/projects/{project_id}/convert`

Convert Studio Project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.convert(
    project_id="21m00Tcm4TlvDq8ikWAM",
    regenerate_outdated=True,
)
```

**Parameters:**

- `project_id` (required)
- `regenerate_outdated`

</details>

<details><summary><code>client.studio.projects.get_muted_tracks(...)</code></summary>

`GET /v1/studio/projects/{project_id}/muted-tracks`

Get Project Muted Tracks

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.get_muted_tracks(
    project_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)

</details>

## ContentClient

<details><summary><code>client.studio.projects.content.update(...)</code></summary>

`POST /v1/studio/projects/{project_id}/content`

Update Studio Project Content

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.content.update(
    project_id="21m00Tcm4TlvDq8ikWAM",
    from_content_json="[{\"name\": \"Chapter A\", \"blocks\": [{\"sub_type\": \"p\", \"nodes\": [{\"voice_id\": \"6lCwbsX1yVjD49QmpkT0\", \"text\": \"A\", \"type\": \"tts_node\"}, {\"voice_id\": \"6lCwbsX1yVjD49QmpkT1\", \"text\": \"B\", \"type\": \"tts_node\"}]}, {\"sub_type\": \"h1\", \"nodes\": [{\"voice_id\": \"6lCwbsX1yVjD49QmpkT0\", \"text\": \"C\", \"type\": \"tts_node\"}, {\"voice_id\": \"6lCwbsX1yVjD49QmpkT1\", \"text\": \"D\", \"type\": \"tts_node\"}]}]}, {\"name\": \"Chapter B\", \"blocks\": [{\"sub_type\": \"p\", \"nodes\": [{\"voice_id\": \"6lCwbsX1yVjD49QmpkT0\", \"text\": \"E\", \"type\": \"tts_node\"}, {\"voice_id\": \"6lCwbsX1yVjD49QmpkT1\", \"text\": \"F\", \"type\": \"tts_node\"}]}, {\"sub_type\": \"h2\", \"nodes\": [{\"voice_id\": \"6lCwbsX1yVjD49QmpkT0\", \"text\": \"G\", \"type\": \"tts_node\"}, {\"voice_id\": \"6lCwbsX1yVjD49QmpkT1\", \"text\": \"H\", \"type\": \"tts_node\"}]}]}]",
)
```

**Parameters:**

- `project_id` (required)

</details>

## ChaptersClient

<details><summary><code>client.studio.projects.chapters.convert(...)</code></summary>

`POST /v1/studio/projects/{project_id}/chapters/{chapter_id}/convert`

Convert Chapter

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.chapters.convert(
    project_id="21m00Tcm4TlvDq8ikWAM",
    chapter_id="21m00Tcm4TlvDq8ikWAM",
    regenerate_outdated=False,
)
```

**Parameters:**

- `project_id` (required)
- `chapter_id` (required)
- `regenerate_outdated`

</details>

<details><summary><code>client.studio.projects.chapters.list(...)</code></summary>

`GET /v1/studio/projects/{project_id}/chapters`

List Chapters

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.chapters.list(
    project_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.studio.projects.chapters.create(...)</code></summary>

`POST /v1/studio/projects/{project_id}/chapters`

Create Chapter

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.chapters.create(
    project_id="21m00Tcm4TlvDq8ikWAM",
    name="Chapter 1",
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.studio.projects.chapters.get(...)</code></summary>

`GET /v1/studio/projects/{project_id}/chapters/{chapter_id}`

Get Chapter

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.chapters.get(
    project_id="21m00Tcm4TlvDq8ikWAM",
    chapter_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)
- `chapter_id` (required)

</details>

<details><summary><code>client.studio.projects.chapters.update(...)</code></summary>

`POST /v1/studio/projects/{project_id}/chapters/{chapter_id}`

Update Chapter

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.chapters.update(
    project_id="21m00Tcm4TlvDq8ikWAM",
    chapter_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)
- `chapter_id` (required)

</details>

<details><summary><code>client.studio.projects.chapters.delete(...)</code></summary>

`DELETE /v1/studio/projects/{project_id}/chapters/{chapter_id}`

Delete Chapter

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.chapters.delete(
    project_id="21m00Tcm4TlvDq8ikWAM",
    chapter_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)
- `chapter_id` (required)

</details>

## SnapshotsClient

<details><summary><code>client.studio.projects.snapshots.list(...)</code></summary>

`GET /v1/studio/projects/{project_id}/snapshots`

List Studio Project Snapshots

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.snapshots.list(
    project_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.studio.projects.snapshots.get(...)</code></summary>

`GET /v1/studio/projects/{project_id}/snapshots/{project_snapshot_id}`

Get Project Snapshot

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.snapshots.get(
    project_id="21m00Tcm4TlvDq8ikWAM",
    project_snapshot_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)
- `project_snapshot_id` (required)

</details>

<details><summary><code>client.studio.projects.snapshots.stream(...)</code></summary>

`POST /v1/studio/projects/{project_id}/snapshots/{project_snapshot_id}/stream`

Stream Studio Project Audio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.studio.projects.snapshots.stream(
    project_id="21m00Tcm4TlvDq8ikWAM",
    project_snapshot_id="21m00Tcm4TlvDq8ikWAM",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `project_id` (required)
- `project_snapshot_id` (required)

</details>

<details><summary><code>client.studio.projects.snapshots.stream_archive(...)</code></summary>

`POST /v1/studio/projects/{project_id}/snapshots/{project_snapshot_id}/archive`

Stream Archive With Studio Project Audio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.studio.projects.snapshots.stream_archive(
    project_id="21m00Tcm4TlvDq8ikWAM",
    project_snapshot_id="21m00Tcm4TlvDq8ikWAM",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `project_id` (required)
- `project_snapshot_id` (required)

</details>

<details><summary><code>client.studio.projects.chapters.snapshots.list(...)</code></summary>

`GET /v1/studio/projects/{project_id}/chapters/{chapter_id}/snapshots`

List Chapter Snapshots

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.chapters.snapshots.list(
    project_id="21m00Tcm4TlvDq8ikWAM",
    chapter_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)
- `chapter_id` (required)

</details>

<details><summary><code>client.studio.projects.chapters.snapshots.get(...)</code></summary>

`GET /v1/studio/projects/{project_id}/chapters/{chapter_id}/snapshots/{chapter_snapshot_id}`

Get Chapter Snapshot

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.studio.projects.chapters.snapshots.get(
    project_id="21m00Tcm4TlvDq8ikWAM",
    chapter_id="21m00Tcm4TlvDq8ikWAM",
    chapter_snapshot_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)
- `chapter_id` (required)
- `chapter_snapshot_id` (required)

</details>

<details><summary><code>client.studio.projects.chapters.snapshots.stream(...)</code></summary>

`POST /v1/studio/projects/{project_id}/chapters/{chapter_id}/snapshots/{chapter_snapshot_id}/stream`

Stream Chapter Audio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.studio.projects.chapters.snapshots.stream(
    project_id="21m00Tcm4TlvDq8ikWAM",
    chapter_id="21m00Tcm4TlvDq8ikWAM",
    chapter_snapshot_id="21m00Tcm4TlvDq8ikWAM",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `project_id` (required)
- `chapter_id` (required)
- `chapter_snapshot_id` (required)

</details>

## AudioNativeClient

<details><summary><code>client.audio_native.create(...)</code></summary>

`POST /v1/audio-native`

Create audio native project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.audio_native.create(
    name="name",
)
```

</details>

<details><summary><code>client.audio_native.get_settings(...)</code></summary>

`GET /v1/audio-native/{project_id}/settings`

Get Audio Native Project Settings

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.audio_native.get_settings(
    project_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.audio_native.update(...)</code></summary>

`POST /v1/audio-native/{project_id}/content`

Update audio native project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.audio_native.update(
    project_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.audio_native.update_content_from_url(...)</code></summary>

`POST /v1/audio-native/content`

Update Audio-Native Content From Url

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.audio_native.update_content_from_url(
    url="https://elevenlabs.io/blog/the_first_ai_that_can_laugh/",
)
```

</details>

## ProjectClient

<details><summary><code>client.dubbing.project.list(...)</code></summary>

`GET /v1/dubbing/project`

List Dubbing Projects

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import SortDirection1

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.list(
    cursor="cursor",
    page_size=20,
    status="status",
    sort_direction="ASCENDING",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `status`
- `sort_direction`

</details>

<details><summary><code>client.dubbing.project.create(...)</code></summary>

`POST /v1/dubbing/project`

Create Dubbing Project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.create(
    source_url="https://example.com/promo.mp4",
    reference="Q3 marketing video",
    source_language="en",
)
```

</details>

<details><summary><code>client.dubbing.project.get(...)</code></summary>

`GET /v1/dubbing/project/{project_id}`

Get Dubbing Project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.get(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.dubbing.project.delete(...)</code></summary>

`DELETE /v1/dubbing/project/{project_id}`

Delete Dubbing Project

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.delete(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
)
```

**Parameters:**

- `project_id` (required)

</details>

## LanguageClient

<details><summary><code>client.dubbing.project.language.list(...)</code></summary>

`GET /v1/dubbing/project/{project_id}/language`

List Dubbing Language Targets

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.language.list(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    cursor="cursor",
    page_size=20,
    status="status",
)
```

**Parameters:**

- `project_id` (required)
- `cursor`
- `page_size`
- `status`

</details>

<details><summary><code>client.dubbing.project.language.create(...)</code></summary>

`POST /v1/dubbing/project/{project_id}/language`

Create Dubbing Language Target

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.language.create(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    target_language="es",
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.dubbing.project.language.get(...)</code></summary>

`GET /v1/dubbing/project/{project_id}/language/{language_id}`

Get Dubbing Language Target

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.language.get(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
)
```

**Parameters:**

- `project_id` (required)
- `language_id` (required)

</details>

<details><summary><code>client.dubbing.project.language.delete(...)</code></summary>

`DELETE /v1/dubbing/project/{project_id}/language/{language_id}`

Delete Dubbing Language Target

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.language.delete(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
)
```

**Parameters:**

- `project_id` (required)
- `language_id` (required)

</details>

## TranscriptClient

<details><summary><code>client.dubbing.project.transcript.get(...)</code></summary>

`GET /v1/dubbing/project/{project_id}/transcript`

Get Dubbing Transcript

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.transcript.get(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.dubbing.project.transcript.update_segment(...)</code></summary>

`PATCH /v1/dubbing/project/{project_id}/transcript/segment/{segment_id}`

Update Dubbing Transcript Segment

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import DubbingSegmentUpdateRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.transcript.update_segment(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    segment_id="0199a3f0-1c2d-7abc-8def-0123456789ab",
    request=DubbingSegmentUpdateRequest(
        text="Welcome to our latest product demo."
    ),
)
```

**Parameters:**

- `project_id` (required)
- `segment_id` (required)

</details>

<details><summary><code>client.dubbing.project.transcript.delete_segment(...)</code></summary>

`DELETE /v1/dubbing/project/{project_id}/transcript/segment/{segment_id}`

Delete Dubbing Transcript Segment

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.transcript.delete_segment(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    segment_id="0199a3f0-1c2d-7abc-8def-0123456789ab",
)
```

**Parameters:**

- `project_id` (required)
- `segment_id` (required)

</details>

<details><summary><code>client.dubbing.project.transcript.update_segments(...)</code></summary>

`PATCH /v1/dubbing/project/{project_id}/transcript/segments`

Update Dubbing Transcript Segments

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.transcript.update_segments(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    segments={
        "0199a3f0-1c2d-7abc-8def-0123456789ab": {
            "text": "Welcome to our latest product demo."
        },
        "0199a3f0-3e4f-7abc-8def-0123456789cd": {
            "speaker_id": "narrator"
        }
    },
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.dubbing.project.transcript.create_segment(...)</code></summary>

`POST /v1/dubbing/project/{project_id}/transcript/segment`

Add Dubbing Transcript Segment

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.transcript.create_segment(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    text="Thanks for watching.",
    speaker_id="default_speaker",
    start_s=42,
    end_s=44,
)
```

**Parameters:**

- `project_id` (required)

</details>

<details><summary><code>client.dubbing.project.language.transcript.get(...)</code></summary>

`GET /v1/dubbing/project/{project_id}/language/{language_id}/transcript`

Get Dubbing Target Transcript

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.language.transcript.get(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
)
```

**Parameters:**

- `project_id` (required)
- `language_id` (required)

</details>

<details><summary><code>client.dubbing.project.language.transcript.update_segment(...)</code></summary>

`PATCH /v1/dubbing/project/{project_id}/language/{language_id}/transcript/segment/{segment_id}`

Update Dubbing Target Transcript Segment

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import DubbingTargetSegmentUpdateRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.language.transcript.update_segment(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
    segment_id="0199a3f0-1c2d-7abc-8def-0123456789ab",
    request=DubbingTargetSegmentUpdateRequest(
        translation="Bienvenido a nuestra última demostración de producto."
    ),
)
```

**Parameters:**

- `project_id` (required)
- `language_id` (required)
- `segment_id` (required)

</details>

<details><summary><code>client.dubbing.project.language.transcript.update_segments(...)</code></summary>

`PATCH /v1/dubbing/project/{project_id}/language/{language_id}/transcript/segments`

Update Dubbing Target Transcript Segments

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.language.transcript.update_segments(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
    segments={
        "0199a3f0-1c2d-7abc-8def-0123456789ab": {
            "translation": "Bienvenido a nuestra última demostración de producto."
        },
        "0199a3f0-3e4f-7abc-8def-0123456789cd": {
            "translation": "Empecemos."
        }
    },
)
```

**Parameters:**

- `project_id` (required)
- `language_id` (required)

</details>

<details><summary><code>client.dubbing.project.language.transcript.regenerate(...)</code></summary>

`POST /v1/dubbing/project/{project_id}/language/{language_id}/transcript/regenerate`

Regenerate Dubbing Target

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.project.language.transcript.regenerate(
    project_id="proj_1601kwkyxp0hfzvtmyxwqxx6mcy3",
    language_id="lang_1001kwkyxp0je6ktn4knsfrasx5s",
    segment_ids=[
        "0199a3f0-3e4f-7abc-8def-0123456789cd"
    ],
)
```

**Parameters:**

- `project_id` (required)
- `language_id` (required)

</details>

## LipsyncClient

<details><summary><code>client.lipsync.create(...)</code></summary>

`POST /v1/lipsync`

Create Lipsync Job

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.lipsync.create()
```

</details>

<details><summary><code>client.lipsync.get(...)</code></summary>

`GET /v1/lipsync/{lipsync_id}`

Get Lipsync Job

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.lipsync.get(
    lipsync_id="lipsync_id",
)
```

**Parameters:**

- `lipsync_id` (required)

</details>

<details><summary><code>client.lipsync.delete(...)</code></summary>

`DELETE /v1/lipsync/{lipsync_id}`

Delete Lipsync Job

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.lipsync.delete(
    lipsync_id="lipsync_id",
)
```

**Parameters:**

- `lipsync_id` (required)

</details>

## DubbingClient

<details><summary><code>client.dubbing.list(...)</code></summary>

`GET /v1/dubbing`

List Dubs

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ListDubbingStatus, ListFilterByCreator, ListOrderBy, ListOrderDirection

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.list(
    cursor="cursor",
    page_size=100,
    dubbing_status="dubbing",
    dubbing_statuses=[
        "queued"
    ],
    dubbing_models=[
        "dubbing_v1"
    ],
    target_language_codes=[
        "target_language_codes"
    ],
    creation_sources=[
        "flow_node"
    ],
    filter_by_creator="personal",
    order_by="created_at",
    order_direction="DESCENDING",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `dubbing_status`
- `dubbing_statuses`
- `dubbing_models`
- `target_language_codes`
- `creation_sources`
- `filter_by_creator`
- `order_by`
- `order_direction`

</details>

<details><summary><code>client.dubbing.create(...)</code></summary>

`POST /v1/dubbing`

Dub a video or audio file

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.create(
    source_lang="auto",
    target_lang="target_lang",
)
```

</details>

<details><summary><code>client.dubbing.get(...)</code></summary>

`GET /v1/dubbing/{dubbing_id}`

Get dubbing

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.get(
    dubbing_id="dubbing_id",
)
```

**Parameters:**

- `dubbing_id` (required)

</details>

<details><summary><code>client.dubbing.delete(...)</code></summary>

`DELETE /v1/dubbing/{dubbing_id}`

Delete dubbing

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.delete(
    dubbing_id="dubbing_id",
)
```

**Parameters:**

- `dubbing_id` (required)

</details>

## TranscriptsClient

<details><summary><code>client.dubbing.transcripts.get(...)</code></summary>

`GET /v1/dubbing/{dubbing_id}/transcripts/{language_code}/format/{format_type}`

Retrieve A Transcript

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import GetFormatType

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.dubbing.transcripts.get(
    dubbing_id="dubbing_id",
    language_code="source",
    format_type="srt",
)
```

**Parameters:**

- `dubbing_id` (required)
- `language_code` (required)
- `format_type` (required)

</details>

<details><summary><code>client.speech_to_text.transcripts.get(...)</code></summary>

`GET /v1/speech-to-text/transcripts/{transcription_id}`

Get Transcript By Id

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.speech_to_text.transcripts.get(
    transcription_id="transcription_id",
)
```

**Parameters:**

- `transcription_id` (required)

</details>

<details><summary><code>client.speech_to_text.transcripts.delete(...)</code></summary>

`DELETE /v1/speech-to-text/transcripts/{transcription_id}`

Delete Transcript By Id

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.speech_to_text.transcripts.delete(
    transcription_id="transcription_id",
)
```

**Parameters:**

- `transcription_id` (required)

</details>

## ModelsClient

<details><summary><code>client.models.list(...)</code></summary>

`GET /v1/models`

List models

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.models.list()
```

</details>

## ContentProvenanceClient

<details><summary><code>client.content_provenance.watermark(...)</code></summary>

`POST /v1/content-provenance/watermark`

Check Watermark

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.content_provenance.watermark(
    file="file",
)
```

</details>

## RulesClient

<details><summary><code>client.pronunciation_dictionaries.rules.set(...)</code></summary>

`POST /v1/pronunciation-dictionaries/{pronunciation_dictionary_id}/set-rules`

Set pronunciation dictionary rules

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.pronunciation_dictionaries.rules.set(
    pronunciation_dictionary_id="21m00Tcm4TlvDq8ikWAM",
    rules=[
        {
            "string_to_replace": "string_to_replace",
            "type": "alias",
            "alias": "alias"
        }
    ],
)
```

**Parameters:**

- `pronunciation_dictionary_id` (required)

</details>

<details><summary><code>client.pronunciation_dictionaries.rules.add(...)</code></summary>

`POST /v1/pronunciation-dictionaries/{pronunciation_dictionary_id}/add-rules`

Add pronunciation dictionary rules

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.pronunciation_dictionaries.rules.add(
    pronunciation_dictionary_id="21m00Tcm4TlvDq8ikWAM",
    rules=[
        {
            "string_to_replace": "string_to_replace",
            "type": "alias",
            "alias": "alias"
        }
    ],
)
```

**Parameters:**

- `pronunciation_dictionary_id` (required)

</details>

<details><summary><code>client.pronunciation_dictionaries.rules.remove(...)</code></summary>

`POST /v1/pronunciation-dictionaries/{pronunciation_dictionary_id}/remove-rules`

Remove pronunciation dictionary rules

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.pronunciation_dictionaries.rules.remove(
    pronunciation_dictionary_id="21m00Tcm4TlvDq8ikWAM",
    rule_strings=[
        "rule_strings"
    ],
)
```

**Parameters:**

- `pronunciation_dictionary_id` (required)

</details>

<details><summary><code>client.reception.receptionists.rules.create(...)</code></summary>

`POST /v1/reception/customer-facing-agents/{agent_id}/rules`

Add Rule

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.rules.create(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    title="ut sed mag",
    description="deserunt no",
)
```

**Parameters:**

- `agent_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.receptionists.rules.update(...)</code></summary>

`PUT /v1/reception/customer-facing-agents/{agent_id}/rules/{rule_id}`

Update Rule

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.rules.update(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    rule_id="rule_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    title="minim exe",
    description="consect",
)
```

**Parameters:**

- `agent_id` (required)
- `rule_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.receptionists.rules.delete(...)</code></summary>

`DELETE /v1/reception/customer-facing-agents/{agent_id}/rules/{rule_id}`

Delete Rule

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.rules.delete(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    rule_id="rule_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `agent_id` (required)
- `rule_id` (required)
- `xi_workspace_id` (required)

</details>

## ApiKeysClient

<details><summary><code>client.workspaces.api_keys.disable(...)</code></summary>

`POST /v1/workspaces/api-keys/disable`

Disable API key

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspaces.api_keys.disable(
    api_key_name="self",
)
```

**Parameters:**

- `api_key_name` (required)

</details>

<details><summary><code>client.service_accounts.api_keys.list(...)</code></summary>

`GET /v1/service-accounts/{service_account_user_id}/api-keys`

Get API keys

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.service_accounts.api_keys.list(
    service_account_user_id="service_account_user_id",
)
```

**Parameters:**

- `service_account_user_id` (required)

</details>

<details><summary><code>client.service_accounts.api_keys.create(...)</code></summary>

`POST /v1/service-accounts/{service_account_user_id}/api-keys`

Create API key

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.service_accounts.api_keys.create(
    service_account_user_id="service_account_user_id",
    name="name",
    permissions=[
        "text_to_speech"
    ],
)
```

**Parameters:**

- `service_account_user_id` (required)

</details>

<details><summary><code>client.service_accounts.api_keys.update(...)</code></summary>

`PATCH /v1/service-accounts/{service_account_user_id}/api-keys/{api_key_id}`

Update API key

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.service_accounts.api_keys.update(
    service_account_user_id="service_account_user_id",
    api_key_id="api_key_id",
)
```

**Parameters:**

- `service_account_user_id` (required)
- `api_key_id` (required)

</details>

<details><summary><code>client.service_accounts.api_keys.delete(...)</code></summary>

`DELETE /v1/service-accounts/{service_account_user_id}/api-keys/{api_key_id}`

Delete API key

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.service_accounts.api_keys.delete(
    service_account_user_id="service_account_user_id",
    api_key_id="api_key_id",
)
```

**Parameters:**

- `service_account_user_id` (required)
- `api_key_id` (required)

</details>

<details><summary><code>client.service_accounts.api_keys.disable(...)</code></summary>

`POST /v1/service-accounts/{service_account_user_id}/api-keys/{api_key_id}/disable`

Disable Service Account Api Key

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.service_accounts.api_keys.disable(
    service_account_user_id="service_account_user_id",
    api_key_id="api_key_id",
)
```

**Parameters:**

- `service_account_user_id` (required)
- `api_key_id` (required)

</details>

## WorkspaceClient

<details><summary><code>client.workspace.set_third_party_disabling_policy(...)</code></summary>

`POST /v1/workspaces/api-keys/third-party-disabling`

Set Workspace Third-Party Disabling Policy

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.set_third_party_disabling_policy()
```

</details>

## AuditLogsClient

<details><summary><code>client.workspace.audit_logs.list(...)</code></summary>

`GET /v1/workspace/audit-logs`

Get Workspace Audit Logs

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AuditClassName, AuditActivityName

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.audit_logs.list(
    limit=50,
    cursor="cursor",
    time_from_unix_ms=9,
    time_to_unix_ms=10,
    actor_uid="actor_uid",
    class_name="Account Change",
    activity_name="Account Security Change",
)
```

**Parameters:**

- `limit`
- `cursor`
- `time_from_unix_ms`
- `time_to_unix_ms`
- `actor_uid`
- `class_name`
- `activity_name`

</details>

## AuthConnectionsClient

<details><summary><code>client.workspace.auth_connections.list(...)</code></summary>

`GET /v1/workspace/auth-connections`

Get Workspace Auth Connections

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.auth_connections.list()
```

</details>

<details><summary><code>client.workspace.auth_connections.create(...)</code></summary>

`POST /v1/workspace/auth-connections`

Create Workspace Auth Connection

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateOAuth2ClientCredsRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.auth_connections.create(
    request=CreateOAuth2ClientCredsRequest(
        name="name",
        provider="provider",
        client_id="client_id",
        token_url="token_url",
        client_secret="client_secret"
    ),
)
```

</details>

<details><summary><code>client.workspace.auth_connections.update(...)</code></summary>

`PATCH /v1/workspace/auth-connections/{auth_connection_id}`

Update Workspace Auth Connection

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import UpdateOAuth2ClientCredsRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.auth_connections.update(
    auth_connection_id="auth_connection_id",
    request=UpdateOAuth2ClientCredsRequest(

    ),
)
```

**Parameters:**

- `auth_connection_id` (required)

</details>

<details><summary><code>client.workspace.auth_connections.delete(...)</code></summary>

`DELETE /v1/workspace/auth-connections/{auth_connection_id}`

Delete Workspace Auth Connection

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.auth_connections.delete(
    auth_connection_id="auth_connection_id",
)
```

**Parameters:**

- `auth_connection_id` (required)

</details>

## ServiceAccountsClient

<details><summary><code>client.service_accounts.list(...)</code></summary>

`GET /v1/service-accounts`

Get service accounts

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.service_accounts.list()
```

</details>

<details><summary><code>client.service_accounts.create(...)</code></summary>

`POST /v1/service-accounts`

Create Service Account

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.service_accounts.create(
    name="name",
)
```

</details>

## GroupsClient

<details><summary><code>client.workspace.groups.list(...)</code></summary>

`GET /v1/workspace/groups`

List workspace groups

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.groups.list()
```

</details>

<details><summary><code>client.workspace.groups.search(...)</code></summary>

`GET /v1/workspace/groups/search`

Search user group

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.groups.search(
    name="name",
)
```

**Parameters:**

- `name` (required)

</details>

<details><summary><code>client.workspace.groups.update_usage_limit(...)</code></summary>

`PUT /v1/workspace/groups/{group_id}/usage-limit`

Update Billing Group Usage Limit

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.groups.update_usage_limit(
    group_id="group_id",
    usage_limit=0,
)
```

**Parameters:**

- `group_id` (required)

</details>

## MembersClient

<details><summary><code>client.workspace.groups.members.remove(...)</code></summary>

`POST /v1/workspace/groups/{group_id}/members/remove`

Remove member from user group

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.groups.members.remove(
    group_id="group_id",
    email="email",
)
```

**Parameters:**

- `group_id` (required)

</details>

<details><summary><code>client.workspace.groups.members.add(...)</code></summary>

`POST /v1/workspace/groups/{group_id}/members`

Add member to user group

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.groups.members.add(
    group_id="group_id",
    email="email",
)
```

**Parameters:**

- `group_id` (required)

</details>

<details><summary><code>client.workspace.members.list(...)</code></summary>

`GET /v1/workspace/members`

Get Workspace Members

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.members.list()
```

</details>

<details><summary><code>client.workspace.members.update(...)</code></summary>

`POST /v1/workspace/members`

Update member

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.members.update(
    email="email",
)
```

</details>

<details><summary><code>client.workspace.members.get_usage_limit(...)</code></summary>

`GET /v1/workspace/members/{user_id}/usage-limit`

Get Member Usage Limit

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.members.get_usage_limit(
    user_id="user_id",
)
```

**Parameters:**

- `user_id` (required)

</details>

<details><summary><code>client.workspace.members.update_usage_limit(...)</code></summary>

`PUT /v1/workspace/members/{user_id}/usage-limit`

Update Member Usage Limit

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.members.update_usage_limit(
    user_id="user_id",
    usage_limit=1,
)
```

**Parameters:**

- `user_id` (required)

</details>

<details><summary><code>client.reception.team.members.list(...)</code></summary>

`GET /v1/reception/team/members`

Get Team Members

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.team.members.list(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.team.members.update_role(...)</code></summary>

`PATCH /v1/reception/team/members/{user_id}`

Update Team Member Role

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.team.members.update_role(
    user_id="user_id",
    xi_workspace_id="xi-workspace-id",
    role="workspace_admin",
)
```

**Parameters:**

- `user_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.team.members.remove(...)</code></summary>

`DELETE /v1/reception/team/members/{user_id}`

Remove Team Member

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.team.members.remove(
    user_id="user_id",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `user_id` (required)
- `xi_workspace_id` (required)

</details>

## InvitesClient

<details><summary><code>client.workspace.invites.create(...)</code></summary>

`POST /v1/workspace/invites/add`

Invite user

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.invites.create(
    email="john.doe@testmail.com",
)
```

</details>

<details><summary><code>client.workspace.invites.create_batch(...)</code></summary>

`POST /v1/workspace/invites/add-bulk`

Invite Multiple Users

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.invites.create_batch(
    emails=[
        "emails"
    ],
)
```

</details>

<details><summary><code>client.workspace.invites.delete(...)</code></summary>

`DELETE /v1/workspace/invites`

Delete invite

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.invites.delete(
    email="john.doe@testmail.com",
)
```

</details>

<details><summary><code>client.reception.team.invites.list(...)</code></summary>

`GET /v1/reception/team/invites`

Get Pending Team Invites

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.team.invites.list(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.team.invites.create(...)</code></summary>

`POST /v1/reception/team/invites`

Invite Team Member

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.team.invites.create(
    xi_workspace_id="xi-workspace-id",
    email="sam@example.com",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.team.invites.cancel(...)</code></summary>

`DELETE /v1/reception/team/invites`

Cancel Team Invite

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.team.invites.cancel(
    xi_workspace_id="xi-workspace-id",
    email="jane@example.com",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

## ResourcesClient

<details><summary><code>client.workspace.resources.get(...)</code></summary>

`GET /v1/workspace/resources/{resource_id}`

Get Resource

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import WorkspaceResourceType

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.resources.get(
    resource_id="resource_id",
    resource_type="voice",
)
```

**Parameters:**

- `resource_id` (required)
- `resource_type` (required)

</details>

<details><summary><code>client.workspace.resources.share(...)</code></summary>

`POST /v1/workspace/resources/{resource_id}/share`

Share Workspace Resource

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.resources.share(
    resource_id="resource_id",
    role="admin",
    resource_type="voice",
)
```

**Parameters:**

- `resource_id` (required)

</details>

<details><summary><code>client.workspace.resources.unshare(...)</code></summary>

`POST /v1/workspace/resources/{resource_id}/unshare`

Unshare Workspace Resource

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.resources.unshare(
    resource_id="resource_id",
    resource_type="voice",
)
```

**Parameters:**

- `resource_id` (required)

</details>

## WebhooksClient

<details><summary><code>client.webhooks.list(...)</code></summary>

`GET /v1/workspace/webhooks`

List Workspace Webhooks

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.webhooks.list(
    include_usages=True,
)
```

**Parameters:**

- `include_usages`

</details>

<details><summary><code>client.webhooks.create(...)</code></summary>

`POST /v1/workspace/webhooks`

Create Workspace Webhook

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.webhooks.create(
    settings={
        "auth_type": "hmac",
        "name": "name",
        "webhook_url": "webhook_url"
    },
)
```

</details>

<details><summary><code>client.webhooks.update(...)</code></summary>

`PATCH /v1/workspace/webhooks/{webhook_id}`

Update Workspace Webhook

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.webhooks.update(
    webhook_id="G007vmtq9uWYl7SUW9zGS8GZZa1K",
    is_disabled=True,
    name="My Callback Webhook",
)
```

**Parameters:**

- `webhook_id` (required)

</details>

<details><summary><code>client.webhooks.delete(...)</code></summary>

`DELETE /v1/workspace/webhooks/{webhook_id}`

Delete Workspace Webhook

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.webhooks.delete(
    webhook_id="G007vmtq9uWYl7SUW9zGS8GZZa1K",
)
```

**Parameters:**

- `webhook_id` (required)

</details>

<details><summary><code>client.webhooks.test(...)</code></summary>

`POST /v1/workspace/webhooks/{webhook_id}/test`

Send Test Webhook Event

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.webhooks.test(
    webhook_id="webhook_id",
    webhook_type="project_conversion_status",
)
```

**Parameters:**

- `webhook_id` (required)

</details>

<details><summary><code>client.webhooks.redeliver(...)</code></summary>

`POST /v1/workspace/webhooks/{webhook_id}/deliveries/{delivery_id}/redeliver`

Redeliver Webhook Delivery

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.webhooks.redeliver(
    webhook_id="webhook_id",
    delivery_id="delivery_id",
)
```

**Parameters:**

- `webhook_id` (required)
- `delivery_id` (required)

</details>

## SpeechToTextClient

<details><summary><code>client.speech_to_text.convert(...)</code></summary>

`POST /v1/speech-to-text`

Create transcript

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.speech_to_text.convert(
    token="token",
    enable_logging=True,
    model_id="scribe_v2",
)
```

**Parameters:**

- `token`
- `enable_logging`

</details>

## SingleUseClient

<details><summary><code>client.tokens.single_use.create(...)</code></summary>

`POST /v1/single-use-token/{token_type}`

Create Single Use Token

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import SingleUseTokenType

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.tokens.single_use.create(
    token_type="realtime_scribe",
    max_session_duration_seconds=4,
)
```

**Parameters:**

- `token_type` (required)
- `max_session_duration_seconds`

</details>

## ForcedAlignmentClient

<details><summary><code>client.forced_alignment.create(...)</code></summary>

`POST /v1/forced-alignment`

Create Forced Alignment

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.forced_alignment.create(
    file="file",
    text="text",
)
```

</details>

## ConversationsClient

<details><summary><code>client.agents.conversations.get_signed_url(...)</code></summary>

`GET /v1/convai/conversation/get-signed-url`

Get Signed Url

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.get_signed_url(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    include_conversation_id=True,
    branch_id="branch_id",
    version_id="version_id",
    environment="environment",
    debug_events_request=True,
)
```

**Parameters:**

- `agent_id` (required)
- `include_conversation_id`
- `branch_id`
- `version_id`
- `environment`
- `debug_events_request`

</details>

<details><summary><code>client.agents.conversations.get_webrtc_token(...)</code></summary>

`GET /v1/convai/conversation/token`

Get a webrtc token to start a conversation with an agent that requires authorization

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.get_webrtc_token(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    participant_name="participant_name",
    branch_id="branch_id",
    version_id="version_id",
    environment="environment",
    debug_events_request=False,
)
```

**Parameters:**

- `agent_id` (required)
- `participant_name`
- `branch_id`
- `version_id`
- `environment`
- `debug_events_request`

</details>

<details><summary><code>client.agents.conversations.list(...)</code></summary>

`GET /v1/convai/conversations`

List conversations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import EvaluationResultFilter, ListSummaryMode, ConversationInitiationSource, ConversationProduct, SortDirection

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.list(
    cursor="cursor",
    agent_id="agent_id",
    visited_agent_ids=[
        "visited_agent_ids"
    ],
    visited_agent_branch_ids=[
        "visited_agent_branch_ids"
    ],
    triggered_procedure_ids=[
        "triggered_procedure_ids"
    ],
    call_successful="success",
    call_start_before_unix=4,
    call_start_after_unix=0,
    call_duration_min_secs=10,
    call_duration_max_secs=10,
    rating_max=5,
    rating_min=4,
    has_feedback_comment=True,
    user_id="user_id",
    evaluation_params=[
        "evaluation_params"
    ],
    data_collection_params=[
        "data_collection_params"
    ],
    dynamic_variable_params=[
        "dynamic_variable_params"
    ],
    data_collection_filter="data_collection_filter",
    dynamic_variable_filter="dynamic_variable_filter",
    data_collection_ids=[
        "data_collection_ids"
    ],
    evaluation_criteria_ids=[
        "evaluation_criteria_ids"
    ],
    tool_names=[
        "tool_names"
    ],
    tool_names_successful=[
        "tool_names_successful"
    ],
    tool_names_errored=[
        "tool_names_errored"
    ],
    tool_ids=[
        "tool_ids"
    ],
    tool_ids_successful=[
        "tool_ids_successful"
    ],
    tool_ids_errored=[
        "tool_ids_errored"
    ],
    include_invalid_tool_calls=False,
    main_languages=[
        "main_languages"
    ],
    phone_number_ids=[
        "phone_number_ids"
    ],
    whatsapp_phone_number_ids=[
        "whatsapp_phone_number_ids"
    ],
    page_size=30,
    summary_mode="exclude",
    search="search",
    conversation_initiation_source="unknown",
    text_only=False,
    conversation_product_type="agents",
    branch_id="branch_id",
    version_id="version_id",
    parent_conversation_id="parent_conversation_id",
    topic_ids=[
        "topic_ids"
    ],
    exclude_statuses=[
        "initiated"
    ],
    tag_ids=[
        "tag_ids"
    ],
    workflow_node_entered_id="workflow_node_entered_id",
    termination_reasons=[
        "termination_reasons"
    ],
    guardrail_types=[
        "custom"
    ],
    custom_guardrail_names=[
        "custom_guardrail_names"
    ],
    sort_direction="asc",
)
```

**Parameters:**

- `cursor`
- `agent_id`
- `visited_agent_ids`
- `visited_agent_branch_ids`
- `triggered_procedure_ids`
- `call_successful`
- `call_start_before_unix`
- `call_start_after_unix`
- `call_duration_min_secs`
- `call_duration_max_secs`
- `rating_max`
- `rating_min`
- `has_feedback_comment`
- `user_id`
- `evaluation_params`
- `data_collection_params`
- `dynamic_variable_params`
- `data_collection_filter`
- `dynamic_variable_filter`
- `data_collection_ids`
- `evaluation_criteria_ids`
- `tool_names`
- `tool_names_successful`
- `tool_names_errored`
- `tool_ids`
- `tool_ids_successful`
- `tool_ids_errored`
- `include_invalid_tool_calls`
- `main_languages`
- `phone_number_ids`
- `whatsapp_phone_number_ids`
- `page_size`
- `summary_mode`
- `search`
- `conversation_initiation_source`
- `text_only`
- `conversation_product_type`
- `branch_id`
- `version_id`
- `parent_conversation_id`
- `topic_ids`
- `exclude_statuses`
- `tag_ids`
- `workflow_node_entered_id`
- `termination_reasons`
- `guardrail_types`
- `custom_guardrail_names`
- `sort_direction`

</details>

<details><summary><code>client.agents.conversations.create(...)</code></summary>

`POST /v1/convai/conversations`

Create Conversation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.create(
    agent={
        "type": "persisted",
        "agent_id": "agent_id"
    },
)
```

</details>

<details><summary><code>client.agents.conversations.resolve(...)</code></summary>

`GET /v1/convai/conversations/resolve`

Resolve Conversation Reference

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.resolve(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    reference="https://your-domain.zendesk.com/agent/tickets/12345",
)
```

**Parameters:**

- `agent_id` (required)
- `reference` (required)

</details>

<details><summary><code>client.agents.scoped.conversations.resolve(...)</code></summary>

`GET /v1/convai/scoped/conversations/resolve`

Resolve Scoped Conversation Reference

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.conversations.resolve(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    reference="reference",
)
```

**Parameters:**

- `agent_id` (required)
- `reference` (required)

</details>

<details><summary><code>client.agents.conversations.get(...)</code></summary>

`GET /v1/convai/conversations/{conversation_id}`

Get Conversation Details

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import Format1

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.get(
    conversation_id="21m00Tcm4TlvDq8ikWAM",
    format="json",
)
```

**Parameters:**

- `conversation_id` (required)
- `format`

</details>

<details><summary><code>client.agents.conversations.delete(...)</code></summary>

`DELETE /v1/convai/conversations/{conversation_id}`

Delete Conversation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.delete(
    conversation_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `conversation_id` (required)

</details>

<details><summary><code>client.agents.scoped.conversations.get(...)</code></summary>

`GET /v1/convai/scoped/conversations/{conversation_id}`

Get Scoped Conversation Details

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import Format2

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.conversations.get(
    conversation_id="21m00Tcm4TlvDq8ikWAM",
    format="json",
)
```

**Parameters:**

- `conversation_id` (required)
- `format`

</details>

<details><summary><code>client.agents.conversations.get_summary(...)</code></summary>

`GET /v1/convai/conversations/{conversation_id}/summary`

Get Conversation Summary

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.get_summary(
    conversation_id="21m00Tcm4TlvDq8ikWAM",
    max_messages=40,
)
```

**Parameters:**

- `conversation_id` (required)
- `max_messages`

</details>

<details><summary><code>client.agents.conversations.get_sip_messages(...)</code></summary>

`GET /v1/convai/conversations/{conversation_id}/sip-messages`

Get Sip Messages For A Conversation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.get_sip_messages(
    conversation_id="21m00Tcm4TlvDq8ikWAM",
    page_size=20,
    cursor="cursor",
)
```

**Parameters:**

- `conversation_id` (required)
- `page_size`
- `cursor`

</details>

<details><summary><code>client.agents.conversations.send_message(...)</code></summary>

`POST /v1/convai/conversations/{conversation_id}/messages`

Send Conversation Message

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.send_message(
    conversation_id="conversation_id",
    input=[
        {
            "type": "user_message",
            "content": [
                {
                    "type": "text",
                    "text": "text"
                }
            ]
        }
    ],
)
```

**Parameters:**

- `conversation_id` (required)

</details>

<details><summary><code>client.agents.conversations.send_message_stream(...)</code></summary>

`POST /v1/convai/conversations/{conversation_id}/messages/stream`

Send Conversation Message Stream

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.agents.conversations.send_message_stream(
    conversation_id="conversation_id",
    input=[
        {
            "type": "user_message",
            "content": [
                {
                    "type": "text",
                    "text": "text"
                }
            ]
        }
    ],
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `conversation_id` (required)

</details>

<details><summary><code>client.agents.conversations.get_turn(...)</code></summary>

`GET /v1/convai/conversations/{conversation_id}/turns/{turn_id}`

Get Conversation Turn

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.get_turn(
    conversation_id="conversation_id",
    turn_id="7",
)
```

**Parameters:**

- `conversation_id` (required)
- `turn_id` (required)

</details>

<details><summary><code>client.agents.conversations.stop_turn(...)</code></summary>

`POST /v1/convai/conversations/{conversation_id}/stop`

Stop Conversation Turn

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import StopConversationTurnRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.stop_turn(
    conversation_id="conversation_id",
    request=StopConversationTurnRequest(

    ),
)
```

**Parameters:**

- `conversation_id` (required)

</details>

<details><summary><code>client.agents.conversations.stream_turn_events(...)</code></summary>

`GET /v1/convai/conversations/{conversation_id}/turns/{turn_id}/events`

Stream Conversation Turn Events

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.agents.conversations.stream_turn_events(
    conversation_id="conversation_id",
    turn_id="822915",
    last_event_id="Last-Event-ID",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `conversation_id` (required)
- `turn_id` (required)
- `last_event_id`

</details>

<details><summary><code>client.reception.conversations.list(...)</code></summary>

`GET /v1/reception/conversations`

List Conversations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.conversations.list(
    xi_workspace_id="xi-workspace-id",
    agent_id="agent_id",
    cursor="cursor",
    page_size=30,
    call_start_after_unix=5,
    call_start_before_unix=2,
)
```

**Parameters:**

- `xi_workspace_id` (required)
- `agent_id`
- `cursor`
- `page_size`
- `call_start_after_unix`
- `call_start_before_unix`

</details>

<details><summary><code>client.reception.receptionists.conversations.list(...)</code></summary>

`GET /v1/reception/customer-facing-agents/{agent_id}/conversations`

List Receptionist Conversations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.conversations.list(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    cursor="cursor",
    page_size=30,
    call_start_after_unix=6,
    call_start_before_unix=3,
)
```

**Parameters:**

- `agent_id` (required)
- `xi_workspace_id` (required)
- `cursor`
- `page_size`
- `call_start_after_unix`
- `call_start_before_unix`

</details>

<details><summary><code>client.reception.conversations.get(...)</code></summary>

`GET /v1/reception/conversations/{conversation_id}`

Get Conversation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.conversations.get(
    conversation_id="conversation_id",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `conversation_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.conversations.get_recording(...)</code></summary>

`GET /v1/reception/conversations/{conversation_id}/recording`

Get Conversation Recording

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.reception.conversations.get_recording(
    conversation_id="conversation_id",
    xi_workspace_id="xi-workspace-id",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `conversation_id` (required)
- `xi_workspace_id` (required)

</details>

## TwilioClient

<details><summary><code>client.agents.twilio.outbound_call(...)</code></summary>

`POST /v1/convai/twilio/outbound-call`

Handle An Outbound Call Via Twilio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.twilio.outbound_call(
    agent_id="agent_id",
    agent_phone_number_id="agent_phone_number_id",
    to_number="to_number",
)
```

</details>

<details><summary><code>client.agents.twilio.register_call(...)</code></summary>

`POST /v1/convai/twilio/register-call`

Register A Twilio Call And Return Twiml

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.twilio.register_call(
    agent_id="agent_id",
    from_number="from_number",
    to_number="to_number",
)
```

</details>

## ExotelClient

<details><summary><code>client.agents.exotel.outbound_call(...)</code></summary>

`POST /v1/convai/exotel/outbound-call`

Handle An Outbound Call Via Exotel

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.exotel.outbound_call(
    agent_id="agent_id",
    agent_phone_number_id="agent_phone_number_id",
    to_number="to_number",
)
```

</details>

## WhatsappClient

<details><summary><code>client.agents.whatsapp.outbound_call(...)</code></summary>

`POST /v1/convai/whatsapp/outbound-call`

Make An Outbound Call Via Whatsapp

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.whatsapp.outbound_call(
    whatsapp_phone_number_id="whatsapp_phone_number_id",
    whatsapp_user_id="whatsapp_user_id",
    whatsapp_call_permission_request_template_name="whatsapp_call_permission_request_template_name",
    whatsapp_call_permission_request_template_language_code="whatsapp_call_permission_request_template_language_code",
    agent_id="agent_id",
)
```

</details>

<details><summary><code>client.agents.whatsapp.outbound_message(...)</code></summary>

`POST /v1/convai/whatsapp/outbound-message`

Send An Outbound Message Via Whatsapp

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.whatsapp.outbound_message(
    whatsapp_phone_number_id="whatsapp_phone_number_id",
    whatsapp_user_id="whatsapp_user_id",
    template_name="template_name",
    template_language_code="template_language_code",
    template_params=[
        {
            "parameters": [
                {
                    "text": "text"
                }
            ]
        }
    ],
    agent_id="agent_id",
)
```

</details>

## AgentsClient

<details><summary><code>client.agents.create(...)</code></summary>

`POST /v1/convai/agents/create`

Create agent

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.create(
    enable_versioning=True,
    conversation_config={
        "turn": {
            "soft_timeout_config": {
                "message": "Hhmmmm...yeah."
            },
            "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
        },
        "tts": {
            "voice_id": "cjVigY5qzO86Huf0OWal"
        },
        "agent": {
            "language": "en",
            "prompt": {
                "rag": {
                    "max_vector_distance": 0.5,
                    "max_documents_length": 50000,
                    "max_retrieved_rag_chunks_count": 5
                }
            }
        }
    },
    platform_settings={
        "widget": {
            "bg_color": "#ffffff",
            "text_color": "#000000",
            "btn_color": "#000000",
            "btn_text_color": "#ffffff",
            "border_color": "#e1e1e1",
            "focus_color": "#000000"
        }
    },
)
```

**Parameters:**

- `enable_versioning`

</details>

<details><summary><code>client.agents.get(...)</code></summary>

`GET /v1/convai/agents/{agent_id}`

Get agent

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.get(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    version_id="version_id",
    branch_id="branch_id",
    include_procedure_generated_workflow_elements=True,
)
```

**Parameters:**

- `agent_id` (required)
- `version_id`
- `branch_id`
- `include_procedure_generated_workflow_elements`

</details>

<details><summary><code>client.agents.update(...)</code></summary>

`PATCH /v1/convai/agents/{agent_id}`

Update agent

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.update(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    enable_versioning_if_not_enabled=True,
    branch_id="branch_id",
    include_procedure_generated_workflow_elements=True,
    conversation_config={
        "turn": {
            "soft_timeout_config": {
                "message": "Hhmmmm...yeah."
            },
            "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
        },
        "tts": {
            "voice_id": "cjVigY5qzO86Huf0OWal"
        },
        "agent": {
            "language": "en",
            "prompt": {
                "rag": {
                    "max_vector_distance": 0.5,
                    "max_documents_length": 50000,
                    "max_retrieved_rag_chunks_count": 5
                }
            }
        }
    },
    platform_settings={
        "widget": {
            "bg_color": "#ffffff",
            "text_color": "#000000",
            "btn_color": "#000000",
            "btn_text_color": "#ffffff",
            "border_color": "#e1e1e1",
            "focus_color": "#000000"
        }
    },
)
```

**Parameters:**

- `agent_id` (required)
- `enable_versioning_if_not_enabled`
- `branch_id`
- `include_procedure_generated_workflow_elements`

</details>

<details><summary><code>client.agents.delete(...)</code></summary>

`DELETE /v1/convai/agents/{agent_id}`

Delete agent

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.delete(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    force=True,
)
```

**Parameters:**

- `agent_id` (required)
- `force`

</details>

<details><summary><code>client.agents.scoped.agents.get(...)</code></summary>

`GET /v1/convai/scoped/agents/{agent_id}`

Get Scoped Agent

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.agents.get(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    version_id="version_id",
    branch_id="branch_id",
    include_procedure_generated_workflow_elements=True,
)
```

**Parameters:**

- `agent_id` (required)
- `version_id`
- `branch_id`
- `include_procedure_generated_workflow_elements`

</details>

<details><summary><code>client.agents.scoped.agents.update(...)</code></summary>

`PATCH /v1/convai/scoped/agents/{agent_id}`

Update Scoped Agent

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.agents.update(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="branch_id",
    include_procedure_generated_workflow_elements=True,
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id`
- `include_procedure_generated_workflow_elements`

</details>

<details><summary><code>client.agents.list(...)</code></summary>

`GET /v1/convai/agents`

List Agents

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import SortDirection, AgentSortBy

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.list(
    page_size=30,
    search="search",
    archived=False,
    show_only_owned_agents=False,
    created_by_user_id="created_by_user_id",
    tags=[
        "tags"
    ],
    sort_direction="asc",
    sort_by="name",
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `search`
- `archived`
- `show_only_owned_agents`
- `created_by_user_id`
- `tags`
- `sort_direction`
- `sort_by`
- `cursor`

</details>

<details><summary><code>client.agents.duplicate(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/duplicate`

Duplicate Agent

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.duplicate(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.run_tests(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/run-tests`

Run Tests On The Agent

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.run_tests(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    tests=[
        {
            "test_id": "test_id"
        }
    ],
    agent_config_override={
        "conversation_config": {
            "turn": {
                "soft_timeout_config": {
                    "message": "Hhmmmm...yeah."
                },
                "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
            },
            "tts": {
                "voice_id": "cjVigY5qzO86Huf0OWal"
            },
            "agent": {
                "language": "en",
                "prompt": {
                    "rag": {
                        "max_vector_distance": 0.5,
                        "max_documents_length": 50000,
                        "max_retrieved_rag_chunks_count": 5
                    }
                }
            }
        },
        "platform_settings": {
            "widget": {
                "bg_color": "#ffffff",
                "text_color": "#000000",
                "btn_color": "#000000",
                "btn_text_color": "#ffffff",
                "border_color": "#e1e1e1",
                "focus_color": "#000000"
            }
        }
    },
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.rag_index_overview(...)</code></summary>

`GET /v1/convai/knowledge-base/rag-index`

Get Rag Index Overview.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.rag_index_overview()
```

</details>

<details><summary><code>client.agents.get_document_rag_indexes(...)</code></summary>

`GET /v1/convai/knowledge-base/{documentation_id}/rag-index`

Get Rag Indexes Of The Specified Knowledgebase Document.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.get_document_rag_indexes(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `documentation_id` (required)

</details>

<details><summary><code>client.agents.delete_document_rag_index(...)</code></summary>

`DELETE /v1/convai/knowledge-base/{documentation_id}/rag-index/{rag_index_id}`

Delete Rag Index.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.delete_document_rag_index(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
    rag_index_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `documentation_id` (required)
- `rag_index_id` (required)

</details>

## SummariesClient

<details><summary><code>client.agents.summaries.get(...)</code></summary>

`GET /v1/convai/agents/summaries`

Get Agent Summaries

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.summaries.get(
    agent_ids=[
        "agent_ids"
    ],
)
```

**Parameters:**

- `agent_ids`

</details>

<details><summary><code>client.agents.knowledge_base.documents.summaries.get(...)</code></summary>

`GET /v1/convai/knowledge-base/summaries`

Get Knowledge Base Summaries By Ids

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.summaries.get(
    document_ids=[
        "document_ids"
    ],
)
```

**Parameters:**

- `document_ids`

</details>

## SubagentsClient

<details><summary><code>client.agents.subagents.get_dependents(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/subagent-dependents`

Get Agent Subagent Dependents

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.subagents.get_dependents(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    page_size=30,
    cursor="cursor",
)
```

**Parameters:**

- `agent_id` (required)
- `page_size`
- `cursor`

</details>

## WidgetClient

<details><summary><code>client.agents.widget.get(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/widget`

Get Agent Widget Config

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.widget.get(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    conversation_signature="conversation_signature",
)
```

**Parameters:**

- `agent_id` (required)
- `conversation_signature`

</details>

## LinkClient

<details><summary><code>client.agents.link.get(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/link`

Get Shareable Agent Link

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.link.get(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
)
```

**Parameters:**

- `agent_id` (required)

</details>

## AvatarClient

<details><summary><code>client.agents.widget.avatar.create(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/avatar`

Post Agent Avatar

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.widget.avatar.create(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    avatar_file="avatar_file",
)
```

**Parameters:**

- `agent_id` (required)

</details>

## HoldAudioClient

<details><summary><code>client.agents.hold_audio.create(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/hold-audio`

Post Agent Hold Audio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.hold_audio.create(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    hold_audio_file="hold_audio_file",
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.hold_audio.delete(...)</code></summary>

`DELETE /v1/convai/agents/{agent_id}/hold-audio`

Delete Agent Hold Audio

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.hold_audio.delete(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
)
```

**Parameters:**

- `agent_id` (required)

</details>

## KnowledgeBaseClient

<details><summary><code>client.agents.knowledge_base.size(...)</code></summary>

`GET /v1/convai/agent/{agent_id}/knowledge-base/size`

Returns The Size Of The Agent'S Knowledge Base

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.size(
    agent_id="agent_id",
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.list(...)</code></summary>

`GET /v1/convai/knowledge-base`

Get Knowledge Base List

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import SortDirection, KnowledgeBaseSortBy

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.list(
    page_size=30,
    search="search",
    show_only_owned_documents=False,
    created_by_user_id="created_by_user_id",
    types=[
        "file"
    ],
    parent_folder_id="parent_folder_id",
    ancestor_folder_id="ancestor_folder_id",
    folders_first=True,
    sort_direction="asc",
    sort_by="name",
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `search`
- `show_only_owned_documents`
- `created_by_user_id`
- `types`
- `parent_folder_id`
- `ancestor_folder_id`
- `folders_first`
- `sort_direction`
- `sort_by`
- `cursor`

</details>

<details><summary><code>client.agents.knowledge_base.get_or_create_rag_indexes(...)</code></summary>

`POST /v1/convai/knowledge-base/rag-index`

Compute Rag Indexes In Batch

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.get_or_create_rag_indexes(
    items=[
        {
            "document_id": "document_id",
            "create_if_missing": False,
            "model": "e5_mistral_7b_instruct"
        }
    ],
)
```

</details>

<details><summary><code>client.agents.knowledge_base.search(...)</code></summary>

`GET /v1/convai/knowledge-base/search`

Search Knowledge Base Content

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.search(
    query="query",
    page_size=30,
    types=[
        "file"
    ],
    cursor="cursor",
)
```

**Parameters:**

- `query` (required)
- `page_size`
- `types`
- `cursor`

</details>

## LlmUsageClient

<details><summary><code>client.agents.llm_usage.calculate_for_agent(...)</code></summary>

`POST /v1/convai/agent/{agent_id}/llm-usage/calculate`

Calculate Expected Llm Usage For An Agent

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import LlmUsageCalculatorRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.llm_usage.calculate_for_agent(
    agent_id="agent_id",
    request=LlmUsageCalculatorRequestModel(

    ),
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.scoped.agents.llm_usage.calculate(...)</code></summary>

`POST /v1/convai/scoped/agent/{agent_id}/llm-usage/calculate`

Calculate Scoped Expected Llm Usage

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import LlmUsageCalculatorRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.agents.llm_usage.calculate(
    agent_id="agent_id",
    request=LlmUsageCalculatorRequestModel(

    ),
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.llm_usage.calculate(...)</code></summary>

`POST /v1/convai/llm-usage/calculate`

Calculate Expected Llm Usage

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.llm_usage.calculate(
    prompt_length=4,
    number_of_pages=10,
    rag_enabled=True,
)
```

</details>

## TestsClient

<details><summary><code>client.agents.tests.create(...)</code></summary>

`POST /v1/convai/agent-testing/create`

Create Agent Response Test

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateResponseUnitTestRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.create(
    request=CreateResponseUnitTestRequest(
        name="name"
    ),
)
```

</details>

<details><summary><code>client.agents.tests.move(...)</code></summary>

`POST /v1/convai/agent-testing/bulk-move`

Bulk Move Tests To Folder

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.move(
    entity_ids=[
        "entity_ids"
    ],
)
```

</details>

<details><summary><code>client.agents.tests.get(...)</code></summary>

`GET /v1/convai/agent-testing/{test_id}`

Get Agent Response Test By Id

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.get(
    test_id="TeaqRRdTcIfIu2i7BYfT",
)
```

**Parameters:**

- `test_id` (required)

</details>

<details><summary><code>client.agents.tests.update(...)</code></summary>

`PUT /v1/convai/agent-testing/{test_id}`

Update Agent Response Test

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import UpdateResponseUnitTestRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.update(
    test_id="TeaqRRdTcIfIu2i7BYfT",
    request=UpdateResponseUnitTestRequest(
        name="name"
    ),
)
```

**Parameters:**

- `test_id` (required)

</details>

<details><summary><code>client.agents.tests.delete(...)</code></summary>

`DELETE /v1/convai/agent-testing/{test_id}`

Delete Agent Response Test

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.delete(
    test_id="TeaqRRdTcIfIu2i7BYfT",
)
```

**Parameters:**

- `test_id` (required)

</details>

<details><summary><code>client.agents.tests.summaries(...)</code></summary>

`POST /v1/convai/agent-testing/summaries`

Get Agent Response Test Summaries By Ids

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.summaries(
    test_ids=[
        "test_ids"
    ],
)
```

</details>

<details><summary><code>client.agents.tests.list(...)</code></summary>

`GET /v1/convai/agent-testing`

List Agent Response Tests

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ListSortMode, TestSharingMode

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.list(
    cursor="cursor",
    page_size=30,
    search="search",
    parent_folder_id="parent_folder_id",
    types=[
        "llm"
    ],
    include_folders=True,
    sort_mode="default",
    sharing_mode="all",
    created_by_user_id="created_by_user_id",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `search`
- `parent_folder_id`
- `types`
- `include_folders`
- `sort_mode`
- `sharing_mode`
- `created_by_user_id`

</details>

## FoldersClient

<details><summary><code>client.agents.tests.folders.create(...)</code></summary>

`POST /v1/convai/agent-testing/folders`

Create Agent Test Folder

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.folders.create(
    name="name",
)
```

</details>

<details><summary><code>client.agents.tests.folders.get(...)</code></summary>

`GET /v1/convai/agent-testing/folders/{folder_id}`

Get Agent Test Folder By Id

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.folders.get(
    folder_id="tfld_7301khxdkycse5f88fzjdtrterzm",
)
```

**Parameters:**

- `folder_id` (required)

</details>

<details><summary><code>client.agents.tests.folders.update(...)</code></summary>

`PATCH /v1/convai/agent-testing/folders/{folder_id}`

Update Agent Test Folder

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.folders.update(
    folder_id="tfld_7301khxdkycse5f88fzjdtrterzm",
    name="name",
)
```

**Parameters:**

- `folder_id` (required)

</details>

<details><summary><code>client.agents.tests.folders.delete(...)</code></summary>

`DELETE /v1/convai/agent-testing/folders/{folder_id}`

Delete Agent Test Folder

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.folders.delete(
    folder_id="tfld_7301khxdkycse5f88fzjdtrterzm",
    force=True,
)
```

**Parameters:**

- `folder_id` (required)
- `force`

</details>

## InvocationsClient

<details><summary><code>client.agents.tests.invocations.list(...)</code></summary>

`GET /v1/convai/test-invocations`

List Test Invocations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.invocations.list(
    agent_id="agent_id",
    branch_id="branch_id",
    created_by_user_id="created_by_user_id",
    test_id="test_id",
    start_time=0,
    end_time=6,
    version_id="version_id",
    page_size=30,
    search="search",
    cursor="cursor",
)
```

**Parameters:**

- `agent_id`
- `branch_id`
- `created_by_user_id`
- `test_id`
- `start_time`
- `end_time`
- `version_id`
- `page_size`
- `search`
- `cursor`

</details>

<details><summary><code>client.agents.scoped.tests.invocations.list(...)</code></summary>

`GET /v1/convai/scoped/test-invocations`

List Scoped Test Invocations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.tests.invocations.list(
    agent_id="agent_id",
    branch_id="branch_id",
    created_by_user_id="created_by_user_id",
    test_id="test_id",
    start_time=2,
    end_time=7,
    version_id="version_id",
    page_size=30,
    search="search",
    cursor="cursor",
)
```

**Parameters:**

- `agent_id`
- `branch_id`
- `created_by_user_id`
- `test_id`
- `start_time`
- `end_time`
- `version_id`
- `page_size`
- `search`
- `cursor`

</details>

<details><summary><code>client.agents.tests.invocations.get(...)</code></summary>

`GET /v1/convai/test-invocations/{test_invocation_id}`

Get Test Invocation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.invocations.get(
    test_invocation_id="test_invocation_id",
)
```

**Parameters:**

- `test_invocation_id` (required)

</details>

<details><summary><code>client.agents.tests.invocations.update(...)</code></summary>

`PATCH /v1/convai/test-invocations/{test_invocation_id}`

Update Test Invocation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.invocations.update(
    test_invocation_id="test_invocation_id",
    name="name",
)
```

**Parameters:**

- `test_invocation_id` (required)

</details>

<details><summary><code>client.agents.scoped.tests.invocations.get(...)</code></summary>

`GET /v1/convai/scoped/test-invocations/{test_invocation_id}`

Get Scoped Test Invocation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.tests.invocations.get(
    test_invocation_id="test_invocation_id",
)
```

**Parameters:**

- `test_invocation_id` (required)

</details>

<details><summary><code>client.agents.tests.invocations.cancel(...)</code></summary>

`POST /v1/convai/test-invocations/{test_invocation_id}/cancel`

Cancel Test Invocation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.invocations.cancel(
    test_invocation_id="test_invocation_id",
)
```

**Parameters:**

- `test_invocation_id` (required)

</details>

<details><summary><code>client.agents.tests.invocations.resubmit(...)</code></summary>

`POST /v1/convai/test-invocations/{test_invocation_id}/resubmit`

Resubmit Tests

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tests.invocations.resubmit(
    test_invocation_id="test_invocation_id",
    test_run_ids=[
        "test_run_ids"
    ],
    agent_config_override={
        "conversation_config": {
            "turn": {
                "soft_timeout_config": {
                    "message": "Hhmmmm...yeah."
                },
                "noisy_environment_message": "Sorry, I am hearing other people around you. Could you move to a quiet place?"
            },
            "tts": {
                "voice_id": "cjVigY5qzO86Huf0OWal"
            },
            "agent": {
                "language": "en",
                "prompt": {
                    "rag": {
                        "max_vector_distance": 0.5,
                        "max_documents_length": 50000,
                        "max_retrieved_rag_chunks_count": 5
                    }
                }
            }
        },
        "platform_settings": {
            "widget": {
                "bg_color": "#ffffff",
                "text_color": "#000000",
                "btn_color": "#000000",
                "btn_text_color": "#ffffff",
                "border_color": "#e1e1e1",
                "focus_color": "#000000"
            }
        }
    },
    agent_id="agent_id",
)
```

**Parameters:**

- `test_invocation_id` (required)

</details>

## UsersClient

<details><summary><code>client.agents.users.list(...)</code></summary>

`GET /v1/convai/users`

Get Conversation Users

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import UsersSortBy, SortDirection

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.users.list(
    agent_id="agent_id",
    branch_id="branch_id",
    call_start_before_unix=9,
    call_start_after_unix=8,
    search="search",
    page_size=30,
    sort_by="last_contact_unix_secs",
    sort_direction="asc",
    cursor="cursor",
)
```

**Parameters:**

- `agent_id`
- `branch_id`
- `call_start_before_unix`
- `call_start_after_unix`
- `search`
- `page_size`
- `sort_by`
- `sort_direction`
- `cursor`

</details>

## FilesClient

<details><summary><code>client.agents.conversations.files.get(...)</code></summary>

`GET /v1/convai/conversations/{conversation_id}/files/{file_id}`

Get Conversation File

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.agents.conversations.files.get(
    conversation_id="21m00Tcm4TlvDq8ikWAM",
    file_id="file_id",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `conversation_id` (required)
- `file_id` (required)

</details>

<details><summary><code>client.agents.conversations.files.delete(...)</code></summary>

`DELETE /v1/convai/conversations/{conversation_id}/files/{file_id}`

Delete File Upload

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.files.delete(
    file_id="file_id",
    conversation_id="conversation_id",
)
```

**Parameters:**

- `file_id` (required)
- `conversation_id` (required)

</details>

<details><summary><code>client.agents.conversations.files.create(...)</code></summary>

`POST /v1/convai/conversations/{conversation_id}/files`

Upload File

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.files.create(
    conversation_id="conversation_id",
    file="file",
)
```

**Parameters:**

- `conversation_id` (required)

</details>

## FeedbackClient

<details><summary><code>client.agents.conversations.feedback.create(...)</code></summary>

`POST /v1/convai/conversations/{conversation_id}/feedback`

Send Conversation Feedback

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.feedback.create(
    conversation_id="21m00Tcm4TlvDq8ikWAM",
    feedback="like",
)
```

**Parameters:**

- `conversation_id` (required)

</details>

## MessagesClient

<details><summary><code>client.agents.conversations.messages.text_search(...)</code></summary>

`GET /v1/convai/conversations/messages/text-search`

Text Search Conversation Messages

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import EvaluationResultFilter, TextSearchSummaryMode, ConversationInitiationSource, ConversationProduct, MessageSearchSortBy

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.messages.text_search(
    text_query="refund policy",
    agent_id="agent_id",
    visited_agent_ids=[
        "visited_agent_ids"
    ],
    visited_agent_branch_ids=[
        "visited_agent_branch_ids"
    ],
    triggered_procedure_ids=[
        "triggered_procedure_ids"
    ],
    call_successful="success",
    call_start_before_unix=4,
    call_start_after_unix=4,
    call_duration_min_secs=1,
    call_duration_max_secs=4,
    rating_max=5,
    rating_min=2,
    has_feedback_comment=False,
    user_id="user_id",
    evaluation_params=[
        "evaluation_params"
    ],
    data_collection_params=[
        "data_collection_params"
    ],
    dynamic_variable_params=[
        "dynamic_variable_params"
    ],
    tool_names=[
        "tool_names"
    ],
    tool_names_successful=[
        "tool_names_successful"
    ],
    tool_names_errored=[
        "tool_names_errored"
    ],
    tool_ids=[
        "tool_ids"
    ],
    tool_ids_successful=[
        "tool_ids_successful"
    ],
    tool_ids_errored=[
        "tool_ids_errored"
    ],
    include_invalid_tool_calls=True,
    main_languages=[
        "main_languages"
    ],
    phone_number_ids=[
        "phone_number_ids"
    ],
    whatsapp_phone_number_ids=[
        "whatsapp_phone_number_ids"
    ],
    exclude_statuses=[
        "initiated"
    ],
    termination_reasons=[
        "termination_reasons"
    ],
    page_size=20,
    summary_mode="exclude",
    conversation_initiation_source="unknown",
    text_only=False,
    conversation_product_type="agents",
    branch_id="branch_id",
    version_id="version_id",
    topic_ids=[
        "topic_ids"
    ],
    sort_by="search_score",
    cursor="cursor",
)
```

**Parameters:**

- `text_query` (required)
- `agent_id`
- `visited_agent_ids`
- `visited_agent_branch_ids`
- `triggered_procedure_ids`
- `call_successful`
- `call_start_before_unix`
- `call_start_after_unix`
- `call_duration_min_secs`
- `call_duration_max_secs`
- `rating_max`
- `rating_min`
- `has_feedback_comment`
- `user_id`
- `evaluation_params`
- `data_collection_params`
- `dynamic_variable_params`
- `tool_names`
- `tool_names_successful`
- `tool_names_errored`
- `tool_ids`
- `tool_ids_successful`
- `tool_ids_errored`
- `include_invalid_tool_calls`
- `main_languages`
- `phone_number_ids`
- `whatsapp_phone_number_ids`
- `exclude_statuses`
- `termination_reasons`
- `page_size`
- `summary_mode`
- `conversation_initiation_source`
- `text_only`
- `conversation_product_type`
- `branch_id`
- `version_id`
- `topic_ids`
- `sort_by`
- `cursor`

</details>

<details><summary><code>client.agents.conversations.messages.search(...)</code></summary>

`GET /v1/convai/conversations/messages/smart-search`

Smart Search Conversation Messages

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.messages.search(
    text_query="Customer asking to cancel and get money back",
    agent_id="agent_id",
    branch_id="branch_id",
    page_size=20,
    cursor="cursor",
)
```

**Parameters:**

- `text_query` (required)
- `agent_id`
- `branch_id`
- `page_size`
- `cursor`

</details>

## TagsClient

<details><summary><code>client.agents.conversations.tags.assign(...)</code></summary>

`POST /v1/convai/conversations/{conversation_id}/tags`

Assign Conversation Tags

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.tags.assign(
    conversation_id="conversation_id",
    tag_ids=[
        "tag_ids"
    ],
)
```

**Parameters:**

- `conversation_id` (required)

</details>

<details><summary><code>client.agents.conversations.tags.unassign(...)</code></summary>

`DELETE /v1/convai/conversations/{conversation_id}/tags/{tag_id}`

Unassign Conversation Tag

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.tags.unassign(
    conversation_id="conversation_id",
    tag_id="tag_id",
)
```

**Parameters:**

- `conversation_id` (required)
- `tag_id` (required)

</details>

<details><summary><code>client.agents.conversations.tags.list(...)</code></summary>

`GET /v1/convai/tags`

List Conversation Tags

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.tags.list(
    page_size=100,
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `cursor`

</details>

<details><summary><code>client.agents.conversations.tags.create(...)</code></summary>

`POST /v1/convai/tags`

Create Conversation Tag

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.tags.create(
    title="title",
)
```

</details>

<details><summary><code>client.agents.conversations.tags.get(...)</code></summary>

`GET /v1/convai/tags/{tag_id}`

Get Conversation Tag

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.tags.get(
    tag_id="tag_id",
)
```

**Parameters:**

- `tag_id` (required)

</details>

<details><summary><code>client.agents.conversations.tags.update(...)</code></summary>

`PATCH /v1/convai/tags/{tag_id}`

Update Conversation Tag

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.tags.update(
    tag_id="tag_id",
)
```

**Parameters:**

- `tag_id` (required)

</details>

<details><summary><code>client.agents.conversations.tags.delete(...)</code></summary>

`DELETE /v1/convai/tags/{tag_id}`

Delete Conversation Tag

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.tags.delete(
    tag_id="tag_id",
)
```

**Parameters:**

- `tag_id` (required)

</details>

<details><summary><code>client.customer_support.tags.list(...)</code></summary>

`GET /v1/support/tags`

List Ticket Tags

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.tags.list(
    ids=[
        "ids"
    ],
    include_archived=True,
    page_size=100,
    cursor="cursor",
)
```

**Parameters:**

- `ids`
- `include_archived`
- `page_size`
- `cursor`

</details>

<details><summary><code>client.customer_support.tags.create(...)</code></summary>

`POST /v1/support/tags`

Create Ticket Tag

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.tags.create(
    name="name",
)
```

</details>

<details><summary><code>client.customer_support.tags.update(...)</code></summary>

`PATCH /v1/support/tags/{tag_id}`

Update Ticket Tag

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.tags.update(
    tag_id="tag_id",
)
```

**Parameters:**

- `tag_id` (required)

</details>

## IssuesClient

<details><summary><code>client.agents.issues.list(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/issues`

List Agent Issues

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AgentIssueStatus, AgentIssueSortBy

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.list(
    agent_id="agent_id",
    page_size=100,
    conversation_id="conversation_id",
    status="open",
    sources=[
        "qa"
    ],
    priorities=[
        "low"
    ],
    sort_by="created_at",
    owner_user_id="owner_user_id",
    assignee_user_id="assignee_user_id",
    label="label",
    merged_into_issue_id="merged_into_issue_id",
    merged_into_ticket_id="merged_into_ticket_id",
    search="search",
    cursor="cursor",
)
```

**Parameters:**

- `agent_id` (required)
- `page_size`
- `conversation_id`
- `status`
- `sources`
- `priorities`
- `sort_by`
- `owner_user_id`
- `assignee_user_id`
- `label`
- `merged_into_issue_id`
- `merged_into_ticket_id`
- `search`
- `cursor`

</details>

<details><summary><code>client.agents.issues.create_manual(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/issues`

Create Manual Agent Issue

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateManualIssueRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.create_manual(
    agent_id="agent_id",
    request=CreateManualIssueRequestModel(
        qa_comment="qa_comment"
    ),
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.issues.list_for_workspace(...)</code></summary>

`GET /v1/convai/issues`

List Workspace Agent Issues

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AgentIssueStatus, AgentIssueSortBy

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.list_for_workspace(
    page_size=100,
    agent_id="agent_id",
    conversation_id="conversation_id",
    status="open",
    sources=[
        "qa"
    ],
    priorities=[
        "low"
    ],
    sort_by="created_at",
    owner_user_id="owner_user_id",
    assignee_user_id="assignee_user_id",
    label="label",
    merged_into_issue_id="merged_into_issue_id",
    merged_into_ticket_id="merged_into_ticket_id",
    search="search",
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `agent_id`
- `conversation_id`
- `status`
- `sources`
- `priorities`
- `sort_by`
- `owner_user_id`
- `assignee_user_id`
- `label`
- `merged_into_issue_id`
- `merged_into_ticket_id`
- `search`
- `cursor`

</details>

<details><summary><code>client.agents.issues.create(...)</code></summary>

`POST /v1/convai/issues`

Create Agent Issue

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateAgentIssueRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.create(
    request=CreateAgentIssueRequestModel(
        conversation_id="conversation_id"
    ),
)
```

</details>

<details><summary><code>client.agents.issues.list_assignable_users(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/issues/assignable-users`

Get Agent Issue Assignable Users

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.list_assignable_users(
    agent_id="agent_id",
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.issues.get(...)</code></summary>

`GET /v1/convai/issues/{issue_id}`

Get Agent Issue

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.get(
    issue_id="issue_id",
)
```

**Parameters:**

- `issue_id` (required)

</details>

<details><summary><code>client.agents.issues.update(...)</code></summary>

`PATCH /v1/convai/issues/{issue_id}`

Update Agent Issue

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import PatchAgentIssueRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.update(
    issue_id="issue_id",
    request=PatchAgentIssueRequestModel(

    ),
)
```

**Parameters:**

- `issue_id` (required)

</details>

<details><summary><code>client.agents.issues.delete(...)</code></summary>

`DELETE /v1/convai/issues/{issue_id}`

Delete Agent Issue

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.delete(
    issue_id="issue_id",
)
```

**Parameters:**

- `issue_id` (required)

</details>

<details><summary><code>client.agents.issues.add_comment(...)</code></summary>

`POST /v1/convai/issues/{issue_id}/comments`

Add Comment To Agent Issue

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AddIssueCommentRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.add_comment(
    issue_id="issue_id",
    request=AddIssueCommentRequestModel(
        comment="comment"
    ),
)
```

**Parameters:**

- `issue_id` (required)

</details>

<details><summary><code>client.agents.issues.merge(...)</code></summary>

`POST /v1/convai/issues/{issue_id}/merge`

Merge Agent Issues

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import MergeAgentIssuesRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.merge(
    issue_id="issue_id",
    request=MergeAgentIssuesRequestModel(
        source_issue_ids=[
            "source_issue_ids"
        ]
    ),
)
```

**Parameters:**

- `issue_id` (required)

</details>

<details><summary><code>client.agents.issues.add_turn_comment(...)</code></summary>

`POST /v1/convai/issues/{issue_id}/turn-comments`

Add Turn Comment To Agent Issue

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AddTurnCommentRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.issues.add_turn_comment(
    issue_id="issue_id",
    request=AddTurnCommentRequestModel(
        turn_index=10,
        comment="comment"
    ),
)
```

**Parameters:**

- `issue_id` (required)

</details>

## TriageTicketsClient

<details><summary><code>client.agents.triage_tickets.list(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/triage-tickets`

List Agent Issues (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AgentIssueStatus, AgentIssueSortBy

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.list(
    agent_id="agent_id",
    page_size=100,
    conversation_id="conversation_id",
    status="open",
    sources=[
        "qa"
    ],
    priorities=[
        "low"
    ],
    sort_by="created_at",
    owner_user_id="owner_user_id",
    assignee_user_id="assignee_user_id",
    label="label",
    merged_into_issue_id="merged_into_issue_id",
    merged_into_ticket_id="merged_into_ticket_id",
    search="search",
    cursor="cursor",
)
```

**Parameters:**

- `agent_id` (required)
- `page_size`
- `conversation_id`
- `status`
- `sources`
- `priorities`
- `sort_by`
- `owner_user_id`
- `assignee_user_id`
- `label`
- `merged_into_issue_id`
- `merged_into_ticket_id`
- `search`
- `cursor`

</details>

<details><summary><code>client.agents.triage_tickets.create_manual(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/triage-tickets`

Create Manual Agent Issue (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateManualIssueRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.create_manual(
    agent_id="agent_id",
    request=CreateManualIssueRequestModel(
        qa_comment="qa_comment"
    ),
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.triage_tickets.list_for_workspace(...)</code></summary>

`GET /v1/convai/triage-tickets`

List Workspace Agent Issues (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AgentIssueStatus, AgentIssueSortBy

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.list_for_workspace(
    page_size=100,
    agent_id="agent_id",
    conversation_id="conversation_id",
    status="open",
    sources=[
        "qa"
    ],
    priorities=[
        "low"
    ],
    sort_by="created_at",
    owner_user_id="owner_user_id",
    assignee_user_id="assignee_user_id",
    label="label",
    merged_into_issue_id="merged_into_issue_id",
    merged_into_ticket_id="merged_into_ticket_id",
    search="search",
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `agent_id`
- `conversation_id`
- `status`
- `sources`
- `priorities`
- `sort_by`
- `owner_user_id`
- `assignee_user_id`
- `label`
- `merged_into_issue_id`
- `merged_into_ticket_id`
- `search`
- `cursor`

</details>

<details><summary><code>client.agents.triage_tickets.create(...)</code></summary>

`POST /v1/convai/triage-tickets`

Create Agent Issue (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateAgentIssueRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.create(
    request=CreateAgentIssueRequestModel(
        conversation_id="conversation_id"
    ),
)
```

</details>

<details><summary><code>client.agents.triage_tickets.list_assignable_users(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/triage-tickets/assignable-users`

Get Agent Issue Assignable Users (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.list_assignable_users(
    agent_id="agent_id",
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.triage_tickets.get(...)</code></summary>

`GET /v1/convai/triage-tickets/{agentqa_ticket_id}`

Get Agent Issue (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.get(
    agentqa_ticket_id="agentqa_ticket_id",
)
```

**Parameters:**

- `agentqa_ticket_id` (required)

</details>

<details><summary><code>client.agents.triage_tickets.update(...)</code></summary>

`PATCH /v1/convai/triage-tickets/{agentqa_ticket_id}`

Update Agent Issue (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import PatchAgentIssueRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.update(
    agentqa_ticket_id="agentqa_ticket_id",
    request=PatchAgentIssueRequestModel(

    ),
)
```

**Parameters:**

- `agentqa_ticket_id` (required)

</details>

<details><summary><code>client.agents.triage_tickets.delete(...)</code></summary>

`DELETE /v1/convai/triage-tickets/{agentqa_ticket_id}`

Delete Agent Issue (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.delete(
    agentqa_ticket_id="agentqa_ticket_id",
)
```

**Parameters:**

- `agentqa_ticket_id` (required)

</details>

<details><summary><code>client.agents.triage_tickets.add_comment(...)</code></summary>

`POST /v1/convai/triage-tickets/{agentqa_ticket_id}/comments`

Add Comment To Agent Issue (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AddIssueCommentRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.add_comment(
    agentqa_ticket_id="agentqa_ticket_id",
    request=AddIssueCommentRequestModel(
        comment="comment"
    ),
)
```

**Parameters:**

- `agentqa_ticket_id` (required)

</details>

<details><summary><code>client.agents.triage_tickets.merge(...)</code></summary>

`POST /v1/convai/triage-tickets/{agentqa_ticket_id}/merge`

Merge Agent Issues (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import MergeAgentIssuesRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.merge(
    agentqa_ticket_id="agentqa_ticket_id",
    request=MergeAgentIssuesRequestModel(
        source_issue_ids=[
            "source_issue_ids"
        ]
    ),
)
```

**Parameters:**

- `agentqa_ticket_id` (required)

</details>

<details><summary><code>client.agents.triage_tickets.add_turn_comment(...)</code></summary>

`POST /v1/convai/triage-tickets/{agentqa_ticket_id}/turn-comments`

Add Turn Comment To Agent Issue (Deprecated)

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AddTurnCommentRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.triage_tickets.add_turn_comment(
    agentqa_ticket_id="agentqa_ticket_id",
    request=AddTurnCommentRequestModel(
        turn_index=10,
        comment="comment"
    ),
)
```

**Parameters:**

- `agentqa_ticket_id` (required)

</details>

## PhoneNumbersClient

<details><summary><code>client.agents.phone_numbers.list(...)</code></summary>

`GET /v1/convai/phone-numbers`

List Phone Numbers

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import TelephonyProvider

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.phone_numbers.list(
    provider="twilio",
    agent_id="agent_id",
    branch_id="branch_id",
)
```

**Parameters:**

- `provider`
- `agent_id`
- `branch_id`

</details>

<details><summary><code>client.agents.phone_numbers.create(...)</code></summary>

`POST /v1/convai/phone-numbers`

Import Phone Number

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateTwilioPhoneNumberRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.phone_numbers.create(
    request=CreateTwilioPhoneNumberRequest(
        phone_number="phone_number",
        label="label",
        sid="sid",
        token="token"
    ),
)
```

</details>

<details><summary><code>client.agents.phone_numbers.get(...)</code></summary>

`GET /v1/convai/phone-numbers/{phone_number_id}`

Get Phone Number

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.phone_numbers.get(
    phone_number_id="TeaqRRdTcIfIu2i7BYfT",
)
```

**Parameters:**

- `phone_number_id` (required)

</details>

<details><summary><code>client.agents.phone_numbers.update(...)</code></summary>

`PATCH /v1/convai/phone-numbers/{phone_number_id}`

Update Phone Number

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.phone_numbers.update(
    phone_number_id="TeaqRRdTcIfIu2i7BYfT",
)
```

**Parameters:**

- `phone_number_id` (required)

</details>

<details><summary><code>client.agents.phone_numbers.delete(...)</code></summary>

`DELETE /v1/convai/phone-numbers/{phone_number_id}`

Delete Phone Number

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.phone_numbers.delete(
    phone_number_id="TeaqRRdTcIfIu2i7BYfT",
)
```

**Parameters:**

- `phone_number_id` (required)

</details>

<details><summary><code>client.agents.phone_numbers.list_v_2(...)</code></summary>

`GET /v1/convai/v2/phone-numbers`

List Phone Numbers Page

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import TelephonyProvider, PhoneNumberSortBy, SortDirection

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.phone_numbers.list_v_2(
    page_size=100,
    search="search",
    label="label",
    phone_number="phone_number",
    provider="twilio",
    supports_outbound=False,
    agent_id="agent_id",
    branch_id="branch_id",
    sort_by="label",
    sort_direction="asc",
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `search`
- `label`
- `phone_number`
- `provider`
- `supports_outbound`
- `agent_id`
- `branch_id`
- `sort_by`
- `sort_direction`
- `cursor`

</details>

<details><summary><code>client.agents.phone_numbers.get_sip_messages(...)</code></summary>

`GET /v1/convai/phone-numbers/{phone_number_id}/sip-messages`

Get Sip Messages For A Phone Number

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.phone_numbers.get_sip_messages(
    phone_number_id="TeaqRRdTcIfIu2i7BYfT",
    page_size=20,
    cursor="cursor",
)
```

**Parameters:**

- `phone_number_id` (required)
- `page_size`
- `cursor`

</details>

<details><summary><code>client.reception.phone_numbers.list(...)</code></summary>

`GET /v1/reception/phone-numbers/assignments`

List Phone Numbers

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.phone_numbers.list(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.phone_numbers.create(...)</code></summary>

`POST /v1/reception/phone-numbers/assignments`

Assign Phone Number

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.phone_numbers.create(
    xi_workspace_id="xi-workspace-id",
    customer_facing_agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.phone_numbers.update(...)</code></summary>

`PATCH /v1/reception/phone-numbers/assignments/{phone_assignment_id}`

Move Phone Number

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.phone_numbers.update(
    phone_assignment_id="phone_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    customer_facing_agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
)
```

**Parameters:**

- `phone_assignment_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.phone_numbers.delete(...)</code></summary>

`DELETE /v1/reception/phone-numbers/assignments/{phone_assignment_id}`

Release Phone Number

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.phone_numbers.delete(
    phone_assignment_id="phone_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `phone_assignment_id` (required)
- `xi_workspace_id` (required)

</details>

## LlmClient

<details><summary><code>client.agents.llm.list(...)</code></summary>

`GET /v1/convai/llm/list`

List Available Llms

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.llm.list()
```

</details>

## LiveCountClient

<details><summary><code>client.agents.analytics.live_count.get(...)</code></summary>

`GET /v1/convai/analytics/live-count`

Get Live Count

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analytics.live_count.get(
    agent_id="agent_id",
    agent_ids=[
        "agent_ids"
    ],
)
```

**Parameters:**

- `agent_id`
- `agent_ids`

</details>

## DocumentsClient

<details><summary><code>client.agents.knowledge_base.documents.create_from_url(...)</code></summary>

`POST /v1/convai/knowledge-base/url`

Create Url Document

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.create_from_url(
    url="url",
)
```

</details>

<details><summary><code>client.agents.knowledge_base.documents.create_from_file(...)</code></summary>

`POST /v1/convai/knowledge-base/file`

Create File Document

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.create_from_file(
    file="file",
)
```

</details>

<details><summary><code>client.agents.knowledge_base.documents.create_from_text(...)</code></summary>

`POST /v1/convai/knowledge-base/text`

Create Text Document

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.create_from_text(
    text="text",
)
```

</details>

<details><summary><code>client.agents.knowledge_base.documents.create_folder(...)</code></summary>

`POST /v1/convai/knowledge-base/folder`

Create Folder

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.create_folder(
    name="name",
)
```

</details>

<details><summary><code>client.agents.knowledge_base.documents.get(...)</code></summary>

`GET /v1/convai/knowledge-base/{documentation_id}`

Get Documentation From Knowledge Base

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.get(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
    agent_id="agent_id",
)
```

**Parameters:**

- `documentation_id` (required)
- `agent_id`

</details>

<details><summary><code>client.agents.knowledge_base.documents.update(...)</code></summary>

`PATCH /v1/convai/knowledge-base/{documentation_id}`

Update Document

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.update(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `documentation_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.documents.delete(...)</code></summary>

`DELETE /v1/convai/knowledge-base/{documentation_id}`

Delete Knowledge Base Document Or Folder

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.delete(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
    force=False,
)
```

**Parameters:**

- `documentation_id` (required)
- `force`

</details>

<details><summary><code>client.agents.knowledge_base.documents.get_chunking_override(...)</code></summary>

`GET /v1/convai/knowledge-base/{documentation_id}/chunking-override`

Get Chunking Override

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.get_chunking_override(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `documentation_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.documents.update_chunking_override(...)</code></summary>

`PATCH /v1/convai/knowledge-base/{documentation_id}/chunking-override`

Update Chunking Override

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.update_chunking_override(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
    chunking_override={},
)
```

**Parameters:**

- `documentation_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.documents.get_agents(...)</code></summary>

`GET /v1/convai/knowledge-base/{documentation_id}/dependent-agents`

Get Dependent Agents List

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import KnowledgeBaseDependentType

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.get_agents(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
    dependent_type="direct",
    page_size=30,
    cursor="cursor",
)
```

**Parameters:**

- `documentation_id` (required)
- `dependent_type`
- `page_size`
- `cursor`

</details>

<details><summary><code>client.agents.knowledge_base.documents.get_bulk_agents(...)</code></summary>

`POST /v1/convai/knowledge-base/dependent-agents`

Get Dependent Agents For Multiple Documents

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import KnowledgeBaseDependentType

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.get_bulk_agents(
    dependent_type="direct",
    page_size=30,
    cursor="cursor",
    document_ids=[
        "document_ids"
    ],
)
```

**Parameters:**

- `dependent_type`
- `page_size`
- `cursor`

</details>

<details><summary><code>client.agents.knowledge_base.documents.get_content(...)</code></summary>

`GET /v1/convai/knowledge-base/{documentation_id}/content`

Get Document Content

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.get_content(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `documentation_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.documents.get_source_file_url(...)</code></summary>

`GET /v1/convai/knowledge-base/{documentation_id}/source-file-url`

Get Document Source File Url

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.get_source_file_url(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `documentation_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.documents.move(...)</code></summary>

`POST /v1/convai/knowledge-base/{document_id}/move`

Move Entity To Folder

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.move(
    document_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `document_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.documents.bulk_move(...)</code></summary>

`POST /v1/convai/knowledge-base/bulk-move`

Bulk Move Entities To Folder

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.bulk_move(
    document_ids=[
        "document_ids"
    ],
)
```

</details>

<details><summary><code>client.agents.knowledge_base.documents.bulk_delete(...)</code></summary>

`POST /v1/convai/knowledge-base/bulk-delete`

Bulk Delete Knowledge Base Documents

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.bulk_delete(
    document_ids=[
        "document_ids"
    ],
)
```

</details>

## CrawlJobsClient

<details><summary><code>client.agents.knowledge_base.crawl_jobs.list(...)</code></summary>

`GET /v1/convai/knowledge-base/crawl`

List Ongoing And Recent Crawl Jobs Created By A User

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.crawl_jobs.list(
    include_job_ids=[
        "include_job_ids"
    ],
    page_size=30,
    cursor="cursor",
)
```

**Parameters:**

- `include_job_ids`
- `page_size`
- `cursor`

</details>

<details><summary><code>client.agents.knowledge_base.crawl_jobs.create(...)</code></summary>

`POST /v1/convai/knowledge-base/crawl`

Create Crawl Job

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.crawl_jobs.create(
    url="url",
)
```

</details>

<details><summary><code>client.agents.knowledge_base.crawl_jobs.get(...)</code></summary>

`GET /v1/convai/knowledge-base/crawl/{crawl_job_id}`

Get Crawl Job Details

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.crawl_jobs.get(
    crawl_job_id="crawl_job_id",
)
```

**Parameters:**

- `crawl_job_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.crawl_jobs.cancel(...)</code></summary>

`POST /v1/convai/knowledge-base/crawl/{crawl_job_id}/cancel`

Cancel Crawl Job

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.crawl_jobs.cancel(
    crawl_job_id="crawl_job_id",
)
```

**Parameters:**

- `crawl_job_id` (required)

</details>

## DocumentClient

<details><summary><code>client.agents.knowledge_base.document.update_file(...)</code></summary>

`PATCH /v1/convai/knowledge-base/{documentation_id}/update-file`

Update File Document

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.document.update_file(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
    file="file",
)
```

**Parameters:**

- `documentation_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.document.refresh(...)</code></summary>

`POST /v1/convai/knowledge-base/{documentation_id}/refresh`

Refresh Url Document Content

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.document.refresh(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `documentation_id` (required)

</details>

<details><summary><code>client.agents.knowledge_base.document.compute_rag_index(...)</code></summary>

`POST /v1/convai/knowledge-base/{documentation_id}/rag-index`

Compute Rag Index.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.document.compute_rag_index(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
    model="e5_mistral_7b_instruct",
)
```

**Parameters:**

- `documentation_id` (required)

</details>

## ChunkClient

<details><summary><code>client.agents.knowledge_base.documents.chunk.get(...)</code></summary>

`GET /v1/convai/knowledge-base/{documentation_id}/chunk/{chunk_id}`

Get Documentation Chunk From Knowledge Base

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import EmbeddingModelEnum

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.chunk.get(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
    chunk_id="1",
    embedding_model="e5_mistral_7b_instruct",
)
```

**Parameters:**

- `documentation_id` (required)
- `chunk_id` (required)
- `embedding_model`

</details>

## ChunksClient

<details><summary><code>client.agents.knowledge_base.documents.chunks.list(...)</code></summary>

`GET /v1/convai/knowledge-base/{documentation_id}/chunks`

Get All Rag Chunks For A Document

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import EmbeddingModelEnum

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.knowledge_base.documents.chunks.list(
    documentation_id="21m00Tcm4TlvDq8ikWAM",
    embedding_model="e5_mistral_7b_instruct",
    page_size=30,
    cursor="cursor",
)
```

**Parameters:**

- `documentation_id` (required)
- `embedding_model` (required)
- `page_size`
- `cursor`

</details>

## TopicsClient

<details><summary><code>client.agents.conversations.topics.get(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/topics`

Get Agent Conversation Topics

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import TopicSortBy, SortDirection

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.topics.get(
    agent_id="agent_id",
    page_size=76,
    sort_by="conversations",
    sort_direction="asc",
    from_unix_secs=5,
    to_unix_secs=8,
    include_evaluation_criteria=True,
    cursor="cursor",
)
```

**Parameters:**

- `agent_id` (required)
- `page_size`
- `sort_by`
- `sort_direction`
- `from_unix_secs`
- `to_unix_secs`
- `include_evaluation_criteria`
- `cursor`

</details>

## ToolsClient

<details><summary><code>client.agents.tools.list(...)</code></summary>

`GET /v1/convai/tools`

Get Tools

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import SortDirection, ToolSortBy

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tools.list(
    search="search",
    page_size=38,
    show_only_owned_documents=True,
    created_by_user_id="created_by_user_id",
    types=[
        "webhook"
    ],
    sort_direction="asc",
    sort_by="name",
    used_by_agent_id="used_by_agent_id",
    cursor="cursor",
)
```

**Parameters:**

- `search`
- `page_size`
- `show_only_owned_documents`
- `created_by_user_id`
- `types`
- `sort_direction`
- `sort_by`
- `used_by_agent_id`
- `cursor`

</details>

<details><summary><code>client.agents.tools.create(...)</code></summary>

`POST /v1/convai/tools`

Add Tool

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ToolRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tools.create(
    request=ToolRequestModel(
        tool_config={
            "name": "name",
            "description": "description",
            "api_schema": {
                "url": "url"
            }
        }
    ),
)
```

</details>

<details><summary><code>client.agents.tools.get(...)</code></summary>

`GET /v1/convai/tools/{tool_id}`

Get Tool

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tools.get(
    tool_id="tool_id",
    environment="production",
)
```

**Parameters:**

- `tool_id` (required)
- `environment`

</details>

<details><summary><code>client.agents.tools.update(...)</code></summary>

`PATCH /v1/convai/tools/{tool_id}`

Update Tool

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ToolRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tools.update(
    tool_id="tool_id",
    request=ToolRequestModel(
        tool_config={
            "name": "name",
            "description": "description",
            "api_schema": {
                "url": "url"
            }
        }
    ),
)
```

**Parameters:**

- `tool_id` (required)

</details>

<details><summary><code>client.agents.tools.delete(...)</code></summary>

`DELETE /v1/convai/tools/{tool_id}`

Delete Tool

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tools.delete(
    tool_id="tool_id",
    force=True,
)
```

**Parameters:**

- `tool_id` (required)
- `force`

</details>

<details><summary><code>client.agents.tools.get_dependent_agents(...)</code></summary>

`GET /v1/convai/tools/{tool_id}/dependent-agents`

Get Dependent Agents List

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tools.get_dependent_agents(
    tool_id="tool_id",
    cursor="cursor",
    page_size=30,
    include_branches=True,
)
```

**Parameters:**

- `tool_id` (required)
- `cursor`
- `page_size`
- `include_branches`

</details>

<details><summary><code>client.agents.mcp_servers.tools.list(...)</code></summary>

`GET /v1/convai/mcp-servers/{mcp_server_id}/tools`

List Mcp Server Tools

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.tools.list(
    mcp_server_id="mcp_server_id",
    environment="production",
)
```

**Parameters:**

- `mcp_server_id` (required)
- `environment`

</details>

## ExecutionsClient

<details><summary><code>client.agents.tools.executions.get(...)</code></summary>

`GET /v1/convai/tools/{tool_id}/executions`

Get Tool Executions

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.tools.executions.get(
    tool_id="tool_id",
    cursor="cursor",
    page_size=30,
    is_error=False,
    agent_id="agent_id",
    branch_id="branch_id",
    start_time=6.66,
    end_time=7.31,
)
```

**Parameters:**

- `tool_id` (required)
- `cursor`
- `page_size`
- `is_error`
- `agent_id`
- `branch_id`
- `start_time`
- `end_time`

</details>

## AnalysisItemsClient

<details><summary><code>client.agents.analysis_items.list(...)</code></summary>

`GET /v1/convai/analysis-items`

List Analysis Items

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AnalysisItemKind, SortDirection

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analysis_items.list(
    search="search",
    page_size=19,
    kind="evaluation",
    analysis_item_ids=[
        "analysis_item_ids"
    ],
    created_by_user_id="created_by_user_id",
    sort_direction="asc",
    cursor="cursor",
)
```

**Parameters:**

- `search`
- `page_size`
- `kind`
- `analysis_item_ids`
- `created_by_user_id`
- `sort_direction`
- `cursor`

</details>

<details><summary><code>client.agents.analysis_items.create(...)</code></summary>

`POST /v1/convai/analysis-items`

Create Analysis Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import UserEvaluationAnalysisItem

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analysis_items.create(
    request=UserEvaluationAnalysisItem(
        name="name",
        conversation_goal_prompt="conversation_goal_prompt"
    ),
)
```

</details>

<details><summary><code>client.agents.analysis_items.update_attachments(...)</code></summary>

`PATCH /v1/convai/analysis-items/{analysis_item_id}/attachments`

Update Analysis Item Attachments

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analysis_items.update_attachments(
    analysis_item_id="analysis_item_id",
    source="user",
)
```

**Parameters:**

- `analysis_item_id` (required)

</details>

<details><summary><code>client.agents.analysis_items.get(...)</code></summary>

`GET /v1/convai/analysis-items/{analysis_item_id}`

Get Analysis Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analysis_items.get(
    analysis_item_id="analysis_item_id",
)
```

**Parameters:**

- `analysis_item_id` (required)

</details>

<details><summary><code>client.agents.analysis_items.update(...)</code></summary>

`PATCH /v1/convai/analysis-items/{analysis_item_id}`

Update Analysis Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import UserEvaluationAnalysisItem

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analysis_items.update(
    analysis_item_id="analysis_item_id",
    request=UserEvaluationAnalysisItem(
        name="name",
        conversation_goal_prompt="conversation_goal_prompt"
    ),
)
```

**Parameters:**

- `analysis_item_id` (required)

</details>

<details><summary><code>client.agents.analysis_items.delete(...)</code></summary>

`DELETE /v1/convai/analysis-items/{analysis_item_id}`

Delete Analysis Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analysis_items.delete(
    analysis_item_id="analysis_item_id",
    force=False,
)
```

**Parameters:**

- `analysis_item_id` (required)
- `force`

</details>

<details><summary><code>client.agents.analysis_items.list_versions(...)</code></summary>

`GET /v1/convai/analysis-items/{analysis_item_id}/versions`

List Analysis Item Versions

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analysis_items.list_versions(
    analysis_item_id="analysis_item_id",
    page_size=30,
    cursor="cursor",
)
```

**Parameters:**

- `analysis_item_id` (required)
- `page_size`
- `cursor`

</details>

<details><summary><code>client.agents.analysis_items.copy(...)</code></summary>

`POST /v1/convai/analysis-items/{analysis_item_id}/copy`

Copy Analysis Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analysis_items.copy(
    analysis_item_id="analysis_item_id",
)
```

**Parameters:**

- `analysis_item_id` (required)

</details>

## DependentAgentsClient

<details><summary><code>client.agents.analysis_items.dependent_agents.get(...)</code></summary>

`GET /v1/convai/analysis-items/{analysis_item_id}/dependent-agents`

Get Analysis Item Dependent Agents

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.analysis_items.dependent_agents.get(
    analysis_item_id="analysis_item_id",
    page_size=30,
    cursor="cursor",
)
```

**Parameters:**

- `analysis_item_id` (required)
- `page_size`
- `cursor`

</details>

## SecretsClient

<details><summary><code>client.agents.secrets.list(...)</code></summary>

`GET /v1/convai/secrets`

Get Convai Workspace Secrets

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.secrets.list(
    page_size=19,
    dependency_limit=77,
    search="search",
    include_dependencies=True,
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `dependency_limit`
- `search`
- `include_dependencies`
- `cursor`

</details>

<details><summary><code>client.agents.secrets.create(...)</code></summary>

`POST /v1/convai/secrets`

Create Convai Workspace Secret

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.secrets.create(
    type="new",
    name="name",
    value="value",
)
```

</details>

<details><summary><code>client.agents.secrets.get(...)</code></summary>

`GET /v1/convai/secrets/{secret_id}`

Get Convai Workspace Secret

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.secrets.get(
    secret_id="secret_id",
)
```

**Parameters:**

- `secret_id` (required)

</details>

<details><summary><code>client.agents.secrets.update(...)</code></summary>

`PATCH /v1/convai/secrets/{secret_id}`

Update Convai Workspace Secret

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.secrets.update(
    secret_id="secret_id",
    type="update",
    name="name",
    value="value",
)
```

**Parameters:**

- `secret_id` (required)

</details>

<details><summary><code>client.agents.secrets.delete(...)</code></summary>

`DELETE /v1/convai/secrets/{secret_id}`

Delete Convai Workspace Secret

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.secrets.delete(
    secret_id="secret_id",
)
```

**Parameters:**

- `secret_id` (required)

</details>

<details><summary><code>client.agents.secrets.get_dependencies(...)</code></summary>

`GET /v1/convai/secrets/{secret_id}/dependencies/{resource_type}`

Get Secret Dependencies By Type

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import SecretDependencyResourceType

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.secrets.get_dependencies(
    secret_id="secret_id",
    resource_type="tools",
    page_size=20,
    cursor="cursor",
)
```

**Parameters:**

- `secret_id` (required)
- `resource_type` (required)
- `page_size`
- `cursor`

</details>

## BatchCallsClient

<details><summary><code>client.agents.batch_calls.create(...)</code></summary>

`POST /v1/convai/batch-calling/submit`

Submit A Batch Call Request.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.batch_calls.create(
    call_name="call_name",
    agent_id="agent_id",
    recipients=[
        {}
    ],
)
```

</details>

<details><summary><code>client.agents.batch_calls.list(...)</code></summary>

`GET /v1/convai/batch-calling/workspace`

Get All Batch Calls For A Workspace.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.batch_calls.list(
    limit=100,
    last_doc="last_doc",
    agent_id="agent_id",
)
```

**Parameters:**

- `limit`
- `last_doc`
- `agent_id`

</details>

<details><summary><code>client.agents.batch_calls.get(...)</code></summary>

`GET /v1/convai/batch-calling/{batch_id}`

Get A Batch Call By Id.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.batch_calls.get(
    batch_id="batch_id",
)
```

**Parameters:**

- `batch_id` (required)

</details>

<details><summary><code>client.agents.batch_calls.delete(...)</code></summary>

`DELETE /v1/convai/batch-calling/{batch_id}`

Delete A Batch Call.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.batch_calls.delete(
    batch_id="batch_id",
)
```

**Parameters:**

- `batch_id` (required)

</details>

<details><summary><code>client.agents.batch_calls.cancel(...)</code></summary>

`POST /v1/convai/batch-calling/{batch_id}/cancel`

Cancel A Batch Call.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.batch_calls.cancel(
    batch_id="batch_id",
)
```

**Parameters:**

- `batch_id` (required)

</details>

<details><summary><code>client.agents.batch_calls.retry(...)</code></summary>

`POST /v1/convai/batch-calling/{batch_id}/retry`

Retry A Batch Call.

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.batch_calls.retry(
    batch_id="batch_id",
)
```

**Parameters:**

- `batch_id` (required)

</details>

<details><summary><code>client.agents.batch_calls.export(...)</code></summary>

`GET /v1/convai/batch-calling/{batch_id}/export`

Export Batch Call Results

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.agents.batch_calls.export(
    batch_id="batch_id",
    limit=3,
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `batch_id` (required)
- `limit`

</details>

## SipTrunkClient

<details><summary><code>client.agents.sip_trunk.outbound_call(...)</code></summary>

`POST /v1/convai/sip-trunk/outbound-call`

Handle An Outbound Call Via Sip Trunk

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.sip_trunk.outbound_call(
    agent_id="agent_id",
    agent_phone_number_id="agent_phone_number_id",
    to_number="to_number",
)
```

</details>

## McpServersClient

<details><summary><code>client.agents.mcp_servers.list(...)</code></summary>

`GET /v1/convai/mcp-servers`

List Mcp Servers

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.list()
```

</details>

<details><summary><code>client.agents.mcp_servers.create(...)</code></summary>

`POST /v1/convai/mcp-servers`

Create Mcp Server

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.create(
    config={
        "url": "reprehende",
        "name": "name"
    },
)
```

</details>

<details><summary><code>client.agents.mcp_servers.get(...)</code></summary>

`GET /v1/convai/mcp-servers/{mcp_server_id}`

Get Mcp Server

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.get(
    mcp_server_id="mcp_server_id",
)
```

**Parameters:**

- `mcp_server_id` (required)

</details>

<details><summary><code>client.agents.mcp_servers.update(...)</code></summary>

`PATCH /v1/convai/mcp-servers/{mcp_server_id}`

Update Mcp Server Configuration

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.update(
    mcp_server_id="mcp_server_id",
)
```

**Parameters:**

- `mcp_server_id` (required)

</details>

<details><summary><code>client.agents.mcp_servers.delete(...)</code></summary>

`DELETE /v1/convai/mcp-servers/{mcp_server_id}`

Delete Mcp Server

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.delete(
    mcp_server_id="mcp_server_id",
)
```

**Parameters:**

- `mcp_server_id` (required)

</details>

## ToolApprovalsClient

<details><summary><code>client.agents.mcp_servers.tool_approvals.create(...)</code></summary>

`POST /v1/convai/mcp-servers/{mcp_server_id}/tool-approvals`

Create Mcp Server Tool Approval

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.tool_approvals.create(
    mcp_server_id="mcp_server_id",
    tool_name="tool_name",
    tool_description="tool_description",
)
```

**Parameters:**

- `mcp_server_id` (required)

</details>

<details><summary><code>client.agents.mcp_servers.tool_approvals.delete(...)</code></summary>

`DELETE /v1/convai/mcp-servers/{mcp_server_id}/tool-approvals/{tool_name}`

Delete Mcp Server Tool Approval

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.tool_approvals.delete(
    mcp_server_id="mcp_server_id",
    tool_name="tool_name",
)
```

**Parameters:**

- `mcp_server_id` (required)
- `tool_name` (required)

</details>

## ToolConfigsClient

<details><summary><code>client.agents.mcp_servers.tool_configs.create(...)</code></summary>

`POST /v1/convai/mcp-servers/{mcp_server_id}/tool-configs`

Create Mcp Tool Configuration Override

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.tool_configs.create(
    mcp_server_id="mcp_server_id",
    environment="production",
    tool_name="tool_name",
)
```

**Parameters:**

- `mcp_server_id` (required)
- `environment`

</details>

<details><summary><code>client.agents.mcp_servers.tool_configs.get(...)</code></summary>

`GET /v1/convai/mcp-servers/{mcp_server_id}/tool-configs/{tool_name}`

Get Mcp Tool Configuration Override

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.tool_configs.get(
    mcp_server_id="mcp_server_id",
    tool_name="tool_name",
)
```

**Parameters:**

- `mcp_server_id` (required)
- `tool_name` (required)

</details>

<details><summary><code>client.agents.mcp_servers.tool_configs.update(...)</code></summary>

`PATCH /v1/convai/mcp-servers/{mcp_server_id}/tool-configs/{tool_name}`

Update Mcp Tool Configuration Override

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.tool_configs.update(
    mcp_server_id="mcp_server_id",
    tool_name="tool_name",
    environment="production",
)
```

**Parameters:**

- `mcp_server_id` (required)
- `tool_name` (required)
- `environment`

</details>

<details><summary><code>client.agents.mcp_servers.tool_configs.delete(...)</code></summary>

`DELETE /v1/convai/mcp-servers/{mcp_server_id}/tool-configs/{tool_name}`

Delete Mcp Tool Configuration Override

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.mcp_servers.tool_configs.delete(
    mcp_server_id="mcp_server_id",
    tool_name="tool_name",
)
```

**Parameters:**

- `mcp_server_id` (required)
- `tool_name` (required)

</details>

## WhatsappAccountsClient

<details><summary><code>client.agents.whatsapp_accounts.get(...)</code></summary>

`GET /v1/convai/whatsapp-accounts/{phone_number_id}`

Get Whatsapp Account

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.whatsapp_accounts.get(
    phone_number_id="phone_number_id",
)
```

**Parameters:**

- `phone_number_id` (required)

</details>

<details><summary><code>client.agents.whatsapp_accounts.update(...)</code></summary>

`PATCH /v1/convai/whatsapp-accounts/{phone_number_id}`

Update Whatsapp Account

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.whatsapp_accounts.update(
    phone_number_id="phone_number_id",
)
```

**Parameters:**

- `phone_number_id` (required)

</details>

<details><summary><code>client.agents.whatsapp_accounts.delete(...)</code></summary>

`DELETE /v1/convai/whatsapp-accounts/{phone_number_id}`

Delete Whatsapp Account

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.whatsapp_accounts.delete(
    phone_number_id="phone_number_id",
)
```

**Parameters:**

- `phone_number_id` (required)

</details>

<details><summary><code>client.agents.whatsapp_accounts.list(...)</code></summary>

`GET /v1/convai/whatsapp-accounts`

List Whatsapp Accounts

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.whatsapp_accounts.list(
    agent_id="agent_id",
)
```

**Parameters:**

- `agent_id`

</details>

## BranchesClient

<details><summary><code>client.agents.branches.list(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/branches`

List Agent Branches

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.branches.list(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    include_archived=False,
    limit=100,
    page=1,
    include_commit_status=False,
)
```

**Parameters:**

- `agent_id` (required)
- `include_archived`
- `limit`
- `page`
- `include_commit_status`

</details>

<details><summary><code>client.agents.branches.create(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/branches`

Create A New Branch

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.branches.create(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    parent_version_id="parent_version_id",
    name="name",
    description="description",
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.branches.get(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/branches/{branch_id}`

Get Agent Branch

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.branches.get(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)

</details>

<details><summary><code>client.agents.branches.update(...)</code></summary>

`PATCH /v1/convai/agents/{agent_id}/branches/{branch_id}`

Update Agent Branch

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.branches.update(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)

</details>

<details><summary><code>client.agents.branches.preview_merge(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/branches/{source_branch_id}/merge-preview`

Preview Merged Configuration

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.branches.preview_merge(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    source_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    target_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    force=True,
    include_procedure_generated_workflow_elements=True,
)
```

**Parameters:**

- `agent_id` (required)
- `source_branch_id` (required)
- `target_branch_id` (required)
- `force`
- `include_procedure_generated_workflow_elements`

</details>

<details><summary><code>client.agents.scoped.agents.branches.preview_merge(...)</code></summary>

`GET /v1/convai/scoped/agents/{agent_id}/branches/{source_branch_id}/merge-preview`

Preview Scoped Merged Configuration

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.agents.branches.preview_merge(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    source_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    target_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    force=False,
    include_procedure_generated_workflow_elements=True,
)
```

**Parameters:**

- `agent_id` (required)
- `source_branch_id` (required)
- `target_branch_id` (required)
- `force`
- `include_procedure_generated_workflow_elements`

</details>

<details><summary><code>client.agents.branches.merge(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/branches/{source_branch_id}/merge`

Merge A Branch Into A Target Branch

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.branches.merge(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    source_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    target_branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    conflict_resolutions=[
        {
            "conflict_id": "conversation_config:agent.first_message",
            "choice": "source"
        }
    ],
)
```

**Parameters:**

- `agent_id` (required)
- `source_branch_id` (required)
- `target_branch_id` (required)

</details>

<details><summary><code>client.agents.branches.preview_rebase(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/branches/{branch_id}/rebase-preview`

Preview Rebased Configuration

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.branches.preview_rebase(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    source_branch_id="source_branch_id",
    include_procedure_generated_workflow_elements=True,
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `source_branch_id`
- `include_procedure_generated_workflow_elements`

</details>

<details><summary><code>client.agents.scoped.agents.branches.preview_rebase(...)</code></summary>

`GET /v1/convai/scoped/agents/{agent_id}/branches/{branch_id}/rebase-preview`

Preview Scoped Rebased Configuration

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.agents.branches.preview_rebase(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    source_branch_id="source_branch_id",
    include_procedure_generated_workflow_elements=True,
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `source_branch_id`
- `include_procedure_generated_workflow_elements`

</details>

<details><summary><code>client.agents.branches.rebase(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/branches/{branch_id}/rebase`

Rebase A Branch Onto Main

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.branches.rebase(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    source_branch_id="source_branch_id",
    conflict_resolutions=[
        {
            "conflict_id": "conversation_config:agent.first_message",
            "choice": "source"
        }
    ],
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `source_branch_id`

</details>

<details><summary><code>client.agents.branches.revert(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/branches/{branch_id}/revert`

Revert A Branch To A Version

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.branches.revert(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    version_id="agtvrsn_0901k4aafjxxfxt93gd841r7tv5t",
    expected_tip_version_id="agtvrsn_0901k4aafjxxfxt93gd841r7tv5t",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)

</details>

## VersionsClient

<details><summary><code>client.agents.versions.get(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/versions/{version_id}`

Get Agent Version Metadata

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.versions.get(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    version_id="agtvrsn_0901k4aafjxxfxt93gd841r7tv5t",
)
```

**Parameters:**

- `agent_id` (required)
- `version_id` (required)

</details>

## DeploymentsClient

<details><summary><code>client.agents.deployments.list(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/deployments`

List Agent Deployments

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.deployments.list(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    page=1,
    page_size=30,
)
```

**Parameters:**

- `agent_id` (required)
- `page`
- `page_size`

</details>

<details><summary><code>client.agents.deployments.create(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/deployments`

Create Or Update Deployments

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.deployments.create(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    deployment_request={
        "requests": [
            {
                "branch_id": "agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
                "deployment_strategy": {
                    "traffic_percentage": 0.5
                }
            }
        ]
    },
)
```

**Parameters:**

- `agent_id` (required)

</details>

## DraftsClient

<details><summary><code>client.agents.drafts.create(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/drafts`

Create Agent Draft

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.drafts.create(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    conversation_config={},
    platform_settings={},
    workflow={},
    name="name",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)

</details>

<details><summary><code>client.agents.drafts.delete(...)</code></summary>

`DELETE /v1/convai/agents/{agent_id}/drafts`

Delete Agent Draft

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.drafts.delete(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)

</details>

<details><summary><code>client.agents.scoped.agents.drafts.create(...)</code></summary>

`POST /v1/convai/scoped/agents/{agent_id}/drafts`

Create Scoped Agent Draft

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.scoped.agents.drafts.create(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbrch_8901k4t9z5defmb8vh3e9361y7nj",
    conversation_config={},
    platform_settings={},
    workflow={},
    name="name",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)

</details>

<details><summary><code>client.agents.procedures.drafts.get(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/branches/{branch_id}/procedures/{procedure_id}/draft`

Get Procedure Draft

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.procedures.drafts.get(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
    procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `procedure_id` (required)

</details>

<details><summary><code>client.agents.procedures.drafts.update(...)</code></summary>

`PATCH /v1/convai/agents/{agent_id}/branches/{branch_id}/procedures/{procedure_id}/draft`

Update Procedure Draft

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.procedures.drafts.update(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
    procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
    name="name",
    content="content",
    type="free_form",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `procedure_id` (required)

</details>

<details><summary><code>client.agents.procedures.drafts.delete(...)</code></summary>

`DELETE /v1/convai/agents/{agent_id}/branches/{branch_id}/procedures/{procedure_id}/draft`

Delete Procedure Draft

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.procedures.drafts.delete(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
    procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `procedure_id` (required)

</details>

## MergeProposalsClient

<details><summary><code>client.agents.merge_proposals.list(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/merge-proposals`

List Proposals

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import MergeProposalStatus

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.merge_proposals.list(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    status="open",
    source_branch_id="source_branch_id",
    target_branch_id="target_branch_id",
    search="search",
    page_size=100,
    cursor="cursor",
)
```

**Parameters:**

- `agent_id` (required)
- `status`
- `source_branch_id`
- `target_branch_id`
- `search`
- `page_size`
- `cursor`

</details>

<details><summary><code>client.agents.merge_proposals.create(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/merge-proposals`

Create A Merge Proposal

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.merge_proposals.create(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    source_branch_id="source_branch_id",
    target_branch_id="target_branch_id",
    title="title",
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.merge_proposals.get(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/merge-proposals/{merge_proposal_id}`

Get A Merge Proposal

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.merge_proposals.get(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
)
```

**Parameters:**

- `agent_id` (required)
- `merge_proposal_id` (required)

</details>

<details><summary><code>client.agents.merge_proposals.update(...)</code></summary>

`PATCH /v1/convai/agents/{agent_id}/merge-proposals/{merge_proposal_id}`

Update A Merge Proposal

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.merge_proposals.update(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
)
```

**Parameters:**

- `agent_id` (required)
- `merge_proposal_id` (required)

</details>

<details><summary><code>client.agents.merge_proposals.submit_review(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/merge-proposals/{merge_proposal_id}/reviews`

Review A Merge Proposal

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.merge_proposals.submit_review(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
    state="approved",
)
```

**Parameters:**

- `agent_id` (required)
- `merge_proposal_id` (required)

</details>

<details><summary><code>client.agents.merge_proposals.add_comment(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/merge-proposals/{merge_proposal_id}/comments`

Comment On A Merge Proposal

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.merge_proposals.add_comment(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
    body="body",
)
```

**Parameters:**

- `agent_id` (required)
- `merge_proposal_id` (required)

</details>

<details><summary><code>client.agents.merge_proposals.merge(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/merge-proposals/{merge_proposal_id}/merge`

Merge A Merge Proposal

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.merge_proposals.merge(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    merge_proposal_id="agtmprop_8901k4t9z5defmb8vh3e9361y7nj",
)
```

**Parameters:**

- `agent_id` (required)
- `merge_proposal_id` (required)

</details>

## ConfigClient

<details><summary><code>client.agents.outbound_campaigns.config.get(...)</code></summary>

`GET /v1/convai/outbound-campaigns/config`

Get Outbound Campaign Configuration

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.config.get()
```

</details>

<details><summary><code>client.agents.outbound_campaigns.config.update(...)</code></summary>

`PUT /v1/convai/outbound-campaigns/config`

Replace Outbound Campaign Configuration

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.config.update(
    config={
        "policy": {
            "timezone": "UTC"
        }
    },
)
```

</details>

## OutboundCampaignsClient

<details><summary><code>client.agents.outbound_campaigns.list(...)</code></summary>

`GET /v1/convai/outbound-campaigns/campaigns`

List Outbound Campaigns

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutboundChannel, Mode

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.list(
    page_size=100,
    status=[
        "draft"
    ],
    agent_id="agent_id",
    channel="phone",
    mode="voice",
    search="search",
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `status`
- `agent_id`
- `channel`
- `mode`
- `search`
- `cursor`

</details>

<details><summary><code>client.agents.outbound_campaigns.pause_all(...)</code></summary>

`POST /v1/convai/outbound-campaigns/campaigns/pause-all`

Pause All Outbound Campaigns

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.pause_all()
```

</details>

<details><summary><code>client.agents.outbound_campaigns.stop_all(...)</code></summary>

`POST /v1/convai/outbound-campaigns/campaigns/stop-all`

Stop All Outbound Campaigns

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.stop_all()
```

</details>

<details><summary><code>client.agents.outbound_campaigns.create(...)</code></summary>

`POST /v1/convai/outbound-campaigns/campaigns/submit`

Create An Outbound Campaign

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.create(
    call_name="call_name",
    agent_id="agent_id",
    recipients=[
        {}
    ],
    policy={
        "timezone": "UTC"
    },
    channel_config={
        "agent_phone_number_id": "agent_phone_number_id"
    },
)
```

</details>

<details><summary><code>client.agents.outbound_campaigns.get(...)</code></summary>

`GET /v1/convai/outbound-campaigns/campaigns/{campaign_id}`

Get An Outbound Campaign

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.get(
    campaign_id="campaign_id",
)
```

**Parameters:**

- `campaign_id` (required)

</details>

<details><summary><code>client.agents.outbound_campaigns.get_progress(...)</code></summary>

`GET /v1/convai/outbound-campaigns/campaigns/{campaign_id}/progress`

Get Outbound Campaign Progress

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.get_progress(
    campaign_id="campaign_id",
)
```

**Parameters:**

- `campaign_id` (required)

</details>

<details><summary><code>client.agents.outbound_campaigns.get_follow_up_requests(...)</code></summary>

`GET /v1/convai/outbound-campaigns/campaigns/{campaign_id}/follow-up-requests`

Get Outbound Campaign Follow-Up Requests

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.get_follow_up_requests(
    campaign_id="campaign_id",
)
```

**Parameters:**

- `campaign_id` (required)

</details>

<details><summary><code>client.agents.outbound_campaigns.pause(...)</code></summary>

`POST /v1/convai/outbound-campaigns/campaigns/{campaign_id}/pause`

Pause An Outbound Campaign

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.pause(
    campaign_id="campaign_id",
)
```

**Parameters:**

- `campaign_id` (required)

</details>

<details><summary><code>client.agents.outbound_campaigns.resume(...)</code></summary>

`POST /v1/convai/outbound-campaigns/campaigns/{campaign_id}/resume`

Resume An Outbound Campaign

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.resume(
    campaign_id="campaign_id",
)
```

**Parameters:**

- `campaign_id` (required)

</details>

<details><summary><code>client.agents.outbound_campaigns.stop(...)</code></summary>

`POST /v1/convai/outbound-campaigns/campaigns/{campaign_id}/stop`

Stop An Outbound Campaign

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.stop(
    campaign_id="campaign_id",
)
```

**Parameters:**

- `campaign_id` (required)

</details>

## LeadsClient

<details><summary><code>client.agents.outbound_campaigns.leads.list(...)</code></summary>

`GET /v1/convai/outbound-campaigns/campaigns/{campaign_id}/leads`

List Outbound Campaign Leads

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ListStatusQueryParameter2

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.leads.list(
    campaign_id="campaign_id",
    page_size=100,
    search="search",
    status="in_progress",
    disposition=[
        "campaign_ended"
    ],
    cursor="cursor",
)
```

**Parameters:**

- `campaign_id` (required)
- `page_size`
- `search`
- `status`
- `disposition`
- `cursor`

</details>

<details><summary><code>client.agents.outbound_campaigns.leads.create(...)</code></summary>

`POST /v1/convai/outbound-campaigns/campaigns/{campaign_id}/leads`

Add Leads To An Outbound Campaign

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.leads.create(
    campaign_id="campaign_id",
    recipients=[
        {}
    ],
)
```

**Parameters:**

- `campaign_id` (required)

</details>

<details><summary><code>client.agents.outbound_campaigns.leads.get(...)</code></summary>

`GET /v1/convai/outbound-campaigns/campaigns/{campaign_id}/leads/{lead_id}`

Get An Outbound Campaign Lead

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.leads.get(
    campaign_id="campaign_id",
    lead_id="lead_id",
)
```

**Parameters:**

- `campaign_id` (required)
- `lead_id` (required)

</details>

<details><summary><code>client.agents.outbound_campaigns.leads.delete(...)</code></summary>

`DELETE /v1/convai/outbound-campaigns/campaigns/{campaign_id}/leads/{lead_id}`

Remove An Outbound Campaign Lead

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.leads.delete(
    campaign_id="campaign_id",
    lead_id="lead_id",
)
```

**Parameters:**

- `campaign_id` (required)
- `lead_id` (required)

</details>

## CallsClient

<details><summary><code>client.agents.outbound_campaigns.calls.list(...)</code></summary>

`GET /v1/convai/outbound-campaigns/campaigns/{campaign_id}/calls`

List Outbound Campaign Calls

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CallStatus, Stage

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.calls.list(
    campaign_id="campaign_id",
    page_size=100,
    lead_id="lead_id",
    status="queued",
    call_result=[
        "answered"
    ],
    stage="queued",
    cursor="cursor",
)
```

**Parameters:**

- `campaign_id` (required)
- `page_size`
- `lead_id`
- `status`
- `call_result`
- `stage`
- `cursor`

</details>

<details><summary><code>client.agents.outbound_campaigns.calls.export(...)</code></summary>

`GET /v1/convai/outbound-campaigns/campaigns/{campaign_id}/export`

Export Outbound Campaign Calls

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.agents.outbound_campaigns.calls.export(
    campaign_id="campaign_id",
    limit=1,
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `campaign_id` (required)
- `limit`

</details>

## AttentionClient

<details><summary><code>client.agents.outbound_campaigns.attention.list(...)</code></summary>

`GET /v1/convai/outbound-campaigns/attention`

List Outbound Campaign Attention Items

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.attention.list(
    campaign_id="campaign_id",
    include_resolved=True,
    page_size=100,
    cursor="cursor",
)
```

**Parameters:**

- `campaign_id`
- `include_resolved`
- `page_size`
- `cursor`

</details>

<details><summary><code>client.agents.outbound_campaigns.attention.retry(...)</code></summary>

`POST /v1/convai/outbound-campaigns/attention/{attention_id}/retry`

Retry An Outbound Campaign Attention Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.attention.retry(
    attention_id="attention_id",
)
```

**Parameters:**

- `attention_id` (required)

</details>

<details><summary><code>client.agents.outbound_campaigns.attention.resolve(...)</code></summary>

`POST /v1/convai/outbound-campaigns/attention/{attention_id}/resolve`

Resolve An Outbound Campaign Attention Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.outbound_campaigns.attention.resolve(
    attention_id="attention_id",
    resolution="resolution",
)
```

**Parameters:**

- `attention_id` (required)

</details>

## SpeechEngineClient

<details><summary><code>client.speech_engine.list(...)</code></summary>

`GET /v1/speech-engine`

List Speech Engines

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import SortDirection, AgentSortBy

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.speech_engine.list(
    page_size=30,
    search="search",
    sort_direction="asc",
    sort_by="name",
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `search`
- `sort_direction`
- `sort_by`
- `cursor`

</details>

<details><summary><code>client.speech_engine.create(...)</code></summary>

`POST /v1/speech-engine`

Create Speech Engine

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.speech_engine.create(
    name="Speech Engine",
    speech_engine={
        "ws_url": "ws_url"
    },
    tts={
        "voice_id": "cjVigY5qzO86Huf0OWal"
    },
    language="en",
)
```

</details>

<details><summary><code>client.speech_engine.get(...)</code></summary>

`GET /v1/speech-engine/{speech_engine_id}`

Get Speech Engine

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.speech_engine.get(
    speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
)
```

**Parameters:**

- `speech_engine_id` (required)

</details>

<details><summary><code>client.speech_engine.update(...)</code></summary>

`PATCH /v1/speech-engine/{speech_engine_id}`

Update Speech Engine

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.speech_engine.update(
    speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
    tts={
        "voice_id": "cjVigY5qzO86Huf0OWal"
    },
)
```

**Parameters:**

- `speech_engine_id` (required)

</details>

<details><summary><code>client.speech_engine.delete(...)</code></summary>

`DELETE /v1/speech-engine/{speech_engine_id}`

Delete Speech Engine

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.speech_engine.delete(
    speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
)
```

**Parameters:**

- `speech_engine_id` (required)

</details>

<details><summary><code>client.speech_engine.duplicate(...)</code></summary>

`POST /v1/speech-engine/{speech_engine_id}/duplicate`

Duplicate Speech Engine

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import DuplicateSpeechEngineRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.speech_engine.duplicate(
    speech_engine_id="seng_3701k3ttaq12ewp8b7qv5rfyszkz",
    request=DuplicateSpeechEngineRequest(

    ),
)
```

**Parameters:**

- `speech_engine_id` (required)

</details>

## ProceduresClient

<details><summary><code>client.agents.procedures.list(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/branches/{branch_id}/procedures`

List Procedures

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.procedures.list(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
    agent_version_id="agent_version_id",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `agent_version_id`

</details>

<details><summary><code>client.agents.procedures.create(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/branches/{branch_id}/procedures`

Create Procedure

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateProcedureRequestModel

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.procedures.create(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
    request=CreateProcedureRequestModel(

    ),
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)

</details>

<details><summary><code>client.agents.procedures.compile(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/branches/{branch_id}/procedures/compile`

Legacy: Compile Procedures

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.procedures.compile(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)

</details>

<details><summary><code>client.agents.procedures.get(...)</code></summary>

`GET /v1/convai/agents/{agent_id}/branches/{branch_id}/procedures/{procedure_id}`

Get Procedure

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.procedures.get(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
    procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
    version_id="version_id",
    agent_version_id="agent_version_id",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `procedure_id` (required)
- `version_id`
- `agent_version_id`

</details>

<details><summary><code>client.agents.procedures.remove(...)</code></summary>

`DELETE /v1/convai/agents/{agent_id}/branches/{branch_id}/procedures/{procedure_id}`

Remove Procedure

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.procedures.remove(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
    procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `procedure_id` (required)

</details>

<details><summary><code>client.agents.procedures.update_visibility(...)</code></summary>

`PATCH /v1/convai/agents/{agent_id}/branches/{branch_id}/procedures/{procedure_id}/visibility`

Update Procedure Visibility

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.procedures.update_visibility(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    branch_id="agtbranch_0901k4aafjxxfxt93gd841r7tv5t",
    procedure_id="agtprc_6qbpwdq8n01bxhk44bgjy6f10ck3",
    visibility={
        "expression": {
            "value": "value"
        }
    },
)
```

**Parameters:**

- `agent_id` (required)
- `branch_id` (required)
- `procedure_id` (required)

</details>

<details><summary><code>client.reception.receptionists.procedures.list(...)</code></summary>

`GET /v1/reception/customer-facing-agents/{agent_id}/procedures`

List Procedures

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.procedures.list(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `agent_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.receptionists.procedures.create(...)</code></summary>

`POST /v1/reception/customer-facing-agents/{agent_id}/procedures`

Add Procedure

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.procedures.create(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    name="laborum",
    trigger="estdolor",
    body="1. Ask for the caller's name and order number.\n2. Look up the order and read back its status.",
)
```

**Parameters:**

- `agent_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.receptionists.procedures.update(...)</code></summary>

`PUT /v1/reception/customer-facing-agents/{agent_id}/procedures/{procedure_id}`

Update Procedure

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.procedures.update(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    procedure_id="agtprc_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    name="suntlabo",
    trigger="non Excepteu",
    body="1. Ask for the caller's name and order number.\n2. Look up the order and read back its status.",
)
```

**Parameters:**

- `agent_id` (required)
- `procedure_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.receptionists.procedures.delete(...)</code></summary>

`DELETE /v1/reception/customer-facing-agents/{agent_id}/procedures/{procedure_id}`

Delete Procedure

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.procedures.delete(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    procedure_id="agtprc_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `agent_id` (required)
- `procedure_id` (required)
- `xi_workspace_id` (required)

</details>

## AnalysisClient

<details><summary><code>client.agents.conversations.analysis.run(...)</code></summary>

`POST /v1/convai/conversations/{conversation_id}/analysis/run`

Run Conversation Analysis

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.analysis.run(
    conversation_id="conversation_id",
)
```

**Parameters:**

- `conversation_id` (required)

</details>

<details><summary><code>client.agents.conversations.analysis.run_evaluation(...)</code></summary>

`POST /v1/convai/conversations/{conversation_id}/analysis/evaluations/run`

Run Conversation Evaluation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.conversations.analysis.run_evaluation(
    conversation_id="conversation_id",
    evaluation_id="evaluation_id",
)
```

**Parameters:**

- `conversation_id` (required)

</details>

## UserMemoryClient

<details><summary><code>client.agents.user_memory.erase(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/user-memory/erase`

Erase User Memory

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.user_memory.erase(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    user_id="ausr_01k6m3w9xq4f2c8t7n5b0r1d2e",
    opt_out=True,
)
```

**Parameters:**

- `agent_id` (required)

</details>

<details><summary><code>client.agents.user_memory.export(...)</code></summary>

`POST /v1/convai/agents/{agent_id}/user-memory/export`

Export User Memory

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.user_memory.export(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    user_id="ausr_01k6m3w9xq4f2c8t7n5b0r1d2e",
)
```

**Parameters:**

- `agent_id` (required)

</details>

## FactsClient

<details><summary><code>client.agents.user_memory.facts.delete(...)</code></summary>

`DELETE /v1/convai/agents/{agent_id}/user-memory/facts/{fact_id}`

Delete User Memory Fact

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.user_memory.facts.delete(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    fact_id="umfa_01k6m3w9xq4f2c8t7n5b0r1d2e",
)
```

**Parameters:**

- `agent_id` (required)
- `fact_id` (required)

</details>

## EntitiesClient

<details><summary><code>client.agents.user_memory.entities.delete(...)</code></summary>

`DELETE /v1/convai/agents/{agent_id}/user-memory/entities/{entity_id}`

Delete User Memory Entity

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.user_memory.entities.delete(
    agent_id="agent_3701k3ttaq12ewp8b7qv5rfyszkz",
    entity_id="umen_01k6m3w9xq4f2c8t7n5b0r1d2e",
)
```

**Parameters:**

- `agent_id` (required)
- `entity_id` (required)

</details>

## AgentsUsersClient

<details><summary><code>client.agents.agents_users.find_by_identity(...)</code></summary>

`POST /v1/convai/users/find-by-identity`

Find Agents User By Identity

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.agents_users.find_by_identity(
    namespace="external",
    value="jane@example.com",
)
```

</details>

## EnvironmentVariablesClient

<details><summary><code>client.environment_variables.list(...)</code></summary>

`GET /v1/convai/environment-variables`

List Environment Variables

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ListType

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.environment_variables.list(
    cursor="cursor",
    page_size=100,
    label="label",
    environment="environment",
    type="string",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `label`
- `environment`
- `type`

</details>

<details><summary><code>client.environment_variables.create(...)</code></summary>

`POST /v1/convai/environment-variables`

Create Environment Variable

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateStringEnvironmentVariableRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.environment_variables.create(
    request=CreateStringEnvironmentVariableRequest(
        type="string",
        label="label",
        values={}
    ),
)
```

</details>

<details><summary><code>client.environment_variables.get(...)</code></summary>

`GET /v1/convai/environment-variables/{env_var_id}`

Get Environment Variable

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.environment_variables.get(
    env_var_id="env_var_id",
)
```

**Parameters:**

- `env_var_id` (required)

</details>

<details><summary><code>client.environment_variables.update(...)</code></summary>

`PATCH /v1/convai/environment-variables/{env_var_id}`

Update Environment Variable

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.environment_variables.update(
    env_var_id="env_var_id",
    values={},
)
```

**Parameters:**

- `env_var_id` (required)

</details>

<details><summary><code>client.environment_variables.delete(...)</code></summary>

`DELETE /v1/convai/environment-variables/{env_var_id}`

Delete Environment Variable

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.environment_variables.delete(
    env_var_id="env_var_id",
)
```

**Parameters:**

- `env_var_id` (required)

</details>

## EnvironmentsClient

<details><summary><code>client.environments.list(...)</code></summary>

`GET /v1/convai/environments`

List Environments

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.environments.list()
```

</details>

<details><summary><code>client.environments.create(...)</code></summary>

`POST /v1/convai/environments`

Create Environment

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.environments.create(
    name="name",
)
```

</details>

<details><summary><code>client.environments.delete(...)</code></summary>

`DELETE /v1/convai/environments/{environment}`

Delete Environment

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.environments.delete(
    environment="environment",
)
```

**Parameters:**

- `environment` (required)

</details>

## RequestersClient

<details><summary><code>client.customer_support.requesters.list(...)</code></summary>

`GET /v1/support/requesters`

List Support Requesters

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.requesters.list(
    ids=[
        "ids"
    ],
    page_size=100,
    cursor="cursor",
)
```

**Parameters:**

- `ids`
- `page_size`
- `cursor`

</details>

<details><summary><code>client.customer_support.requesters.sync_slack(...)</code></summary>

`POST /v1/support/requesters/sync/slack`

Sync Slack Requesters

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.requesters.sync_slack(
    integration_connection_id="integration_connection_id",
)
```

</details>

## SlaPoliciesClient

<details><summary><code>client.customer_support.sla_policies.list(...)</code></summary>

`GET /v1/support/sla-policies`

List Ticket Sla Policies

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.sla_policies.list(
    include_archived=False,
    page_size=100,
    cursor="cursor",
)
```

**Parameters:**

- `include_archived`
- `page_size`
- `cursor`

</details>

<details><summary><code>client.customer_support.sla_policies.create(...)</code></summary>

`POST /v1/support/sla-policies`

Create Ticket Sla Policy

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.sla_policies.create(
    name="name",
    targets=[
        {
            "metric": "first_response",
            "duration_secs": 4
        }
    ],
)
```

</details>

<details><summary><code>client.customer_support.sla_policies.get(...)</code></summary>

`GET /v1/support/sla-policies/{policy_id}`

Get Ticket Sla Policy

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.sla_policies.get(
    policy_id="policy_id",
)
```

**Parameters:**

- `policy_id` (required)

</details>

<details><summary><code>client.customer_support.sla_policies.update(...)</code></summary>

`PATCH /v1/support/sla-policies/{policy_id}`

Update Ticket Sla Policy

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.sla_policies.update(
    policy_id="policy_id",
)
```

**Parameters:**

- `policy_id` (required)

</details>

## TicketsClient

<details><summary><code>client.customer_support.tickets.list(...)</code></summary>

`GET /v1/support/tickets`

List Tickets

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import TicketSortBy, SortDirection

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.tickets.list(
    page_size=30,
    cursor="cursor",
    search="search",
    status=[
        "open"
    ],
    priority=[
        "low"
    ],
    sla_status=[
        "overdue"
    ],
    deadline_status=[
        "overdue"
    ],
    requester_user_id=[
        "requester_user_id"
    ],
    assignee_id=[
        "assignee_id"
    ],
    tag_ids=[
        "tag_ids"
    ],
    unassigned=True,
    sort_by="updated_at",
    sort_direction="asc",
)
```

**Parameters:**

- `page_size`
- `cursor`
- `search`
- `status`
- `priority`
- `sla_status`
- `deadline_status`
- `requester_user_id`
- `assignee_id`
- `tag_ids`
- `unassigned`
- `sort_by`
- `sort_direction`

</details>

<details><summary><code>client.customer_support.tickets.create(...)</code></summary>

`POST /v1/support/tickets`

Create Ticket

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.tickets.create(
    requester={
        "value": "value"
    },
    author={},
    subject="subject",
)
```

</details>

<details><summary><code>client.customer_support.tickets.create_message(...)</code></summary>

`POST /v1/support/tickets/{ticket_id}/messages`

Create Ticket Message

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.tickets.create_message(
    ticket_id="ticket_id",
    author={},
    body="body",
    visibility="public",
)
```

**Parameters:**

- `ticket_id` (required)

</details>

<details><summary><code>client.customer_support.tickets.get(...)</code></summary>

`GET /v1/support/tickets/{ticket_id}`

Get Ticket

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.tickets.get(
    ticket_id="ticket_id",
)
```

**Parameters:**

- `ticket_id` (required)

</details>

<details><summary><code>client.customer_support.tickets.update(...)</code></summary>

`PATCH /v1/support/tickets/{ticket_id}`

Update Ticket

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.customer_support.tickets.update(
    ticket_id="ticket_id",
)
```

**Parameters:**

- `ticket_id` (required)

</details>

## RealtimeClient

<details><summary><code>client.agents.realtime.list_conversation_groups(...)</code></summary>

`GET /v1/convai/realtime/conversation-groups`

List Realtime Conversation Groups

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.realtime.list_conversation_groups(
    page_size=100,
    search="search",
    cursor="cursor",
)
```

**Parameters:**

- `page_size`
- `search`
- `cursor`

</details>

<details><summary><code>client.agents.realtime.create_conversation_group(...)</code></summary>

`POST /v1/convai/realtime/conversation-groups`

Create Realtime Conversation Group

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.realtime.create_conversation_group(
    title="title",
)
```

</details>

<details><summary><code>client.agents.realtime.get_conversation_group(...)</code></summary>

`GET /v1/convai/realtime/conversation-groups/{conversation_group_id}`

Get Realtime Conversation Group

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.realtime.get_conversation_group(
    conversation_group_id="conversation_group_id",
)
```

**Parameters:**

- `conversation_group_id` (required)

</details>

<details><summary><code>client.agents.realtime.update_conversation_group(...)</code></summary>

`PATCH /v1/convai/realtime/conversation-groups/{conversation_group_id}`

Update Realtime Conversation Group

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.realtime.update_conversation_group(
    conversation_group_id="conversation_group_id",
)
```

**Parameters:**

- `conversation_group_id` (required)

</details>

<details><summary><code>client.agents.realtime.delete_conversation_group(...)</code></summary>

`DELETE /v1/convai/realtime/conversation-groups/{conversation_group_id}`

Delete Realtime Conversation Group

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.realtime.delete_conversation_group(
    conversation_group_id="conversation_group_id",
)
```

**Parameters:**

- `conversation_group_id` (required)

</details>

<details><summary><code>client.agents.realtime.set_conversation_group(...)</code></summary>

`PUT /v1/convai/realtime/conversations/{conversation_id}/conversation-group`

Set Realtime Conversation Group

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.realtime.set_conversation_group(
    conversation_id="conversation_id",
    conversation_group_id="conversation_group_id",
)
```

**Parameters:**

- `conversation_id` (required)

</details>

<details><summary><code>client.agents.realtime.clear_conversation_group(...)</code></summary>

`DELETE /v1/convai/realtime/conversations/{conversation_id}/conversation-group`

Clear Realtime Conversation Group

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.realtime.clear_conversation_group(
    conversation_id="conversation_id",
)
```

**Parameters:**

- `conversation_id` (required)

</details>

<details><summary><code>client.agents.realtime.create_client_secret(...)</code></summary>

`POST /v1/convai/realtime/client_secrets`

Create Realtime Client Secret

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateClientSecretRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.agents.realtime.create_client_secret(
    request=CreateClientSecretRequest(
        session={
            "audio": {
                "output": {
                    "voice": "default"
                }
            }
        }
    ),
)
```

</details>

## MusicClient

<details><summary><code>client.music.video_to_music(...)</code></summary>

`POST /v1/music/video-to-music`

Video To Music

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AllowedOutputFormats

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.music.video_to_music(
    output_format="mp3_22050_32",
    enable_logging=True,
    videos=[
        "videos"
    ],
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

<details><summary><code>client.music.compose(...)</code></summary>

`POST /v1/music`

Compose Music

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ComposeOutputFormat

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.music.compose(
    output_format="auto",
    enable_logging=True,
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

<details><summary><code>client.music.compose_detailed(...)</code></summary>

`POST /v1/music/detailed`

Compose Music With A Detailed Response

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ComposeDetailedOutputFormat

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.music.compose_detailed(
    output_format="auto",
    enable_logging=True,
    prompt="A prompt for music generation",
    music_length_ms=10000,
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

<details><summary><code>client.music.compose_detailed_stream(...)</code></summary>

`POST /v1/music/detailed/stream`

Stream Composed Music With A Detailed Response

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ComposeDetailedStreamOutputFormat

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.music.compose_detailed_stream(
    output_format="auto",
    enable_logging=True,
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

<details><summary><code>client.music.stream(...)</code></summary>

`POST /v1/music/stream`

Stream Composed Music

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OutputFormatOfTheGeneratedAudio9

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.music.stream(
    output_format="auto",
    enable_logging=True,
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

<details><summary><code>client.music.upload(...)</code></summary>

`POST /v1/music/upload`

Upload Music

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.music.upload(
    file="file",
)
```

</details>

<details><summary><code>client.music.separate_stems(...)</code></summary>

`POST /v1/music/stem-separation`

Stem Separation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import AllowedOutputFormats

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.music.separate_stems(
    output_format="mp3_22050_32",
    enable_logging=True,
    file="file",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `output_format`
- `enable_logging`

</details>

## CompositionPlanClient

<details><summary><code>client.music.composition_plan.create(...)</code></summary>

`POST /v1/music/plan`

Generate Composition Plan

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.music.composition_plan.create(
    enable_logging=True,
    prompt="prompt",
)
```

**Parameters:**

- `enable_logging`

</details>

## FinetunesClient

<details><summary><code>client.music.finetunes.list(...)</code></summary>

`GET /v1/music/finetunes`

Get Music Finetunes

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import FinetuneVisibility, FinetuneCreatedBy, ListSort, SortDirection2

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.music.finetunes.list(
    cursor="cursor",
    page_size=50,
    visibility="private",
    created_by="self",
    sort="created_at",
    sort_direction="asc",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `visibility`
- `created_by`
- `sort`
- `sort_direction`

</details>

<details><summary><code>client.music.finetunes.create(...)</code></summary>

`POST /v1/music/finetunes`

Create Music Finetune

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.music.finetunes.create(
    name="quis Excepteur",
    primary_genre="primary_genre",
)
```

</details>

<details><summary><code>client.music.finetunes.get(...)</code></summary>

`GET /v1/music/finetunes/{finetune_id}`

Get Music Finetune

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.music.finetunes.get(
    finetune_id="finetune_id",
)
```

**Parameters:**

- `finetune_id` (required)

</details>

<details><summary><code>client.music.finetunes.update(...)</code></summary>

`PATCH /v1/music/finetunes/{finetune_id}`

Update Music Finetune

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.music.finetunes.update(
    finetune_id="finetune_id",
)
```

**Parameters:**

- `finetune_id` (required)

</details>

<details><summary><code>client.music.finetunes.delete(...)</code></summary>

`DELETE /v1/music/finetunes/{finetune_id}`

Delete Music Finetune

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.music.finetunes.delete(
    finetune_id="finetune_id",
)
```

**Parameters:**

- `finetune_id` (required)

</details>

## OrdersClient

<details><summary><code>client.productions.orders.list(...)</code></summary>

`GET /v1/productions/orders`

List Orders

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.list(
    page_size=20,
    offset=1,
    status=[
        "open"
    ],
    start_date="2023-07-20T21:03:51.582Z",
    end_date="2023-07-20T21:03:51.582Z",
)
```

**Parameters:**

- `page_size`
- `offset`
- `status`
- `start_date`
- `end_date`

</details>

<details><summary><code>client.productions.orders.create(...)</code></summary>

`POST /v1/productions/orders`

Create Order

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateOrderRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.create(
    request=CreateOrderRequest(
        sandbox=False
    ),
)
```

</details>

<details><summary><code>client.productions.orders.get(...)</code></summary>

`GET /v1/productions/orders/{order_id}`

Get Order

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.get(
    order_id="prodorder_4adhfszc7nu7s60nyesec81rrz",
)
```

**Parameters:**

- `order_id` (required)

</details>

<details><summary><code>client.productions.orders.update(...)</code></summary>

`PATCH /v1/productions/orders/{order_id}`

Update Order

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.update(
    order_id="prodorder_1lcj89nh3i5dy1e6jf343jbveh",
    request={
        "name": "name"
    },
)
```

**Parameters:**

- `order_id` (required)

</details>

<details><summary><code>client.productions.orders.submit(...)</code></summary>

`POST /v1/productions/orders/{order_id}/submit`

Submit Order

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.submit(
    order_id="prodorder_z1u4kxelgc5dnyb46olii3vd94",
)
```

**Parameters:**

- `order_id` (required)

</details>

## MediaClient

<details><summary><code>client.productions.orders.media.register(...)</code></summary>

`POST /v1/productions/orders/{order_id}/media`

Register Media

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.media.register(
    order_id="prodorder_pho4mxsgje1g28cquzsdzyupa7",
    declared_language="declared_language",
)
```

**Parameters:**

- `order_id` (required)

</details>

<details><summary><code>client.productions.orders.media.get(...)</code></summary>

`GET /v1/productions/orders/{order_id}/media/{media_id}`

Get Media Info

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.media.get(
    order_id="prodorder_0fzw8xmr62zyoup5gahjay2rvu",
    media_id="prodmedia_ufsba855oyuusanwg1r7c8wsng",
)
```

**Parameters:**

- `order_id` (required)
- `media_id` (required)

</details>

## ItemsClient

<details><summary><code>client.productions.orders.items.upsert(...)</code></summary>

`POST /v1/productions/orders/{order_id}/items`

Upsert Order Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.items.upsert(
    order_id="prodorder_tkprz4u26qye834135e1pgssy3",
    request={
        "item": {
            "media_id": "prodmedia_rvv33vvqqunnv8fqkjngl2ac05",
            "source_language": "source_language",
            "destination_languages": [
                "destination_languages"
            ],
            "include_captions": True,
            "include_source_captions": True
        }
    },
)
```

**Parameters:**

- `order_id` (required)

</details>

<details><summary><code>client.productions.orders.items.remove(...)</code></summary>

`DELETE /v1/productions/orders/{order_id}/items/{item_id}`

Remove Order Item

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.items.remove(
    order_id="prodorder_7pm6jwz4gil8z907sbpf312fkn",
    item_id="proditem_s2v2vb5bd43komk06o4dxjs55p",
)
```

**Parameters:**

- `order_id` (required)
- `item_id` (required)

</details>

## DeliverablesClient

<details><summary><code>client.productions.orders.deliverables.list(...)</code></summary>

`GET /v1/productions/orders/{order_id}/deliverables`

Get Order Deliverables

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.deliverables.list(
    order_id="prodorder_ry4ureo1oj92ps5l7j4gb2tw32",
)
```

**Parameters:**

- `order_id` (required)

</details>

## LanguagesClient

<details><summary><code>client.productions.orders.languages.list(...)</code></summary>

`GET /v1/productions/orders/languages/{order_item_kind}`

Get Available Languages

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import OrderItemKind

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.productions.orders.languages.list(
    order_item_kind="dub",
)
```

**Parameters:**

- `order_item_kind` (required)

</details>

## PvcClient

<details><summary><code>client.voices.pvc.create(...)</code></summary>

`POST /v1/voices/pvc`

Create PVC voice

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.create(
    name="John Smith",
    language="en",
)
```

</details>

<details><summary><code>client.voices.pvc.update(...)</code></summary>

`POST /v1/voices/pvc/{voice_id}`

Edit Pvc Voice

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.update(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    name="John Smith",
    language="en",
)
```

**Parameters:**

- `voice_id` (required)

</details>

<details><summary><code>client.voices.pvc.train(...)</code></summary>

`POST /v1/voices/pvc/{voice_id}/train`

Run Pvc Training

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.train(
    voice_id="21m00Tcm4TlvDq8ikWAM",
)
```

**Parameters:**

- `voice_id` (required)

</details>

## WaveformClient

<details><summary><code>client.voices.pvc.samples.waveform.get(...)</code></summary>

`GET /v1/voices/pvc/{voice_id}/samples/{sample_id}/waveform`

Retrieve Voice Sample Visual Waveform

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.samples.waveform.get(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    sample_id="VW7YKqPnjY4h39yTbx2L",
)
```

**Parameters:**

- `voice_id` (required)
- `sample_id` (required)

</details>

## SpeakersClient

<details><summary><code>client.voices.pvc.samples.speakers.get(...)</code></summary>

`GET /v1/voices/pvc/{voice_id}/samples/{sample_id}/speakers`

Retrieve Speaker Separation Status

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.samples.speakers.get(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    sample_id="VW7YKqPnjY4h39yTbx2L",
)
```

**Parameters:**

- `voice_id` (required)
- `sample_id` (required)

</details>

<details><summary><code>client.voices.pvc.samples.speakers.separate(...)</code></summary>

`POST /v1/voices/pvc/{voice_id}/samples/{sample_id}/separate-speakers`

Start Speaker Separation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.samples.speakers.separate(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    sample_id="VW7YKqPnjY4h39yTbx2L",
)
```

**Parameters:**

- `voice_id` (required)
- `sample_id` (required)

</details>

## CaptchaClient

<details><summary><code>client.voices.pvc.verification.captcha.get(...)</code></summary>

`GET /v1/voices/pvc/{voice_id}/captcha`

Get Pvc Voice Captcha

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
response = client.voices.pvc.verification.captcha.get(
    voice_id="21m00Tcm4TlvDq8ikWAM",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `voice_id` (required)

</details>

<details><summary><code>client.voices.pvc.verification.captcha.verify(...)</code></summary>

`POST /v1/voices/pvc/{voice_id}/captcha`

Verify Pvc Voice Captcha

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.verification.captcha.verify(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    recording="recording",
)
```

**Parameters:**

- `voice_id` (required)

</details>

## VerificationClient

<details><summary><code>client.voices.pvc.verification.request(...)</code></summary>

`POST /v1/voices/pvc/{voice_id}/verification`

Request Manual Verification

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.voices.pvc.verification.request(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    files=[
        "files"
    ],
)
```

**Parameters:**

- `voice_id` (required)

</details>

## VideoClient

<details><summary><code>client.flows.video.list(...)</code></summary>

`GET /v1/flows/video`

List Video Generations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ListStatusQueryParameter3

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.video.list(
    cursor="cursor",
    page_size=30,
    status="pending",
    model_id="model_id",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `status`
- `model_id`

</details>

<details><summary><code>client.flows.video.create(...)</code></summary>

`POST /v1/flows/video`

Create Video Generation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreatifyAuroraRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.video.create(
    request=CreatifyAuroraRequest(
        model_id="creatify-aurora",
        image={
            "type": "generation",
            "generation_id": "JWr5N6X9ZTqf8jD2LmQb"
        },
        audio={
            "type": "generation",
            "generation_id": "JWr5N6X9ZTqf8jD2LmQb"
        }
    ),
)
```

</details>

<details><summary><code>client.flows.video.get(...)</code></summary>

`GET /v1/flows/video/{generation_id}`

Get Video Generation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.video.get(
    generation_id="generation_id",
)
```

**Parameters:**

- `generation_id` (required)

</details>

## ImageClient

<details><summary><code>client.flows.image.list(...)</code></summary>

`GET /v1/flows/image`

List Image Generations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ListStatusQueryParameter4

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.image.list(
    cursor="cursor",
    page_size=30,
    status="pending",
    model_id="model_id",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `status`
- `model_id`

</details>

<details><summary><code>client.flows.image.create(...)</code></summary>

`POST /v1/flows/image`

Create Image Generation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import GptImage1Request

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.image.create(
    request=GptImage1Request(
        prompt="A corgi in a tiny lifeguard chair on a sunlit beach at golden hour, photorealistic",
        model_id="gpt-image-1"
    ),
)
```

</details>

<details><summary><code>client.flows.image.get(...)</code></summary>

`GET /v1/flows/image/{generation_id}`

Get Image Generation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.image.get(
    generation_id="generation_id",
)
```

**Parameters:**

- `generation_id` (required)

</details>

## RunsClient

<details><summary><code>client.flows.templates.runs.list(...)</code></summary>

`GET /v1/flows/templates/{template_id}/runs`

List Template Runs

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.templates.runs.list(
    template_id="template_id",
    cursor="cursor",
    page_size=30,
    version_id="version_id",
)
```

**Parameters:**

- `template_id` (required)
- `cursor`
- `page_size`
- `version_id`

</details>

<details><summary><code>client.flows.templates.runs.create(...)</code></summary>

`POST /v1/flows/templates/{template_id}/runs`

Create Template Run

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.templates.runs.create(
    template_id="template_id",
    inputs={
        "prompt": "a corgi on a surfboard",
        "reference": {
            "asset_id": "5xM2KqOnZyce22SPZ9d4",
            "type": "asset"
        }
    },
    version_id="latest",
    webhook={
        "type": "all"
    },
)
```

**Parameters:**

- `template_id` (required)

</details>

<details><summary><code>client.flows.templates.runs.get(...)</code></summary>

`GET /v1/flows/templates/{template_id}/runs/{run_id}`

Get Template Run

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.templates.runs.get(
    template_id="template_id",
    run_id="run_id",
)
```

**Parameters:**

- `template_id` (required)
- `run_id` (required)

</details>

## TemplatesClient

<details><summary><code>client.flows.templates.list(...)</code></summary>

`GET /v1/flows/templates`

List Templates

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.templates.list(
    cursor="cursor",
    page_size=10,
    versions_per_template=3,
    search="search",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `versions_per_template`
- `search`

</details>

<details><summary><code>client.flows.templates.get(...)</code></summary>

`GET /v1/flows/templates/{template_id}`

Get Template

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.flows.templates.get(
    template_id="template_id",
    versions_per_template=10,
)
```

**Parameters:**

- `template_id` (required)
- `versions_per_template`

</details>

## AssetsClient

<details><summary><code>client.assets.list(...)</code></summary>

`GET /v1/assets`

List Assets

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.assets.list(
    page_size=30,
    cursor="cursor",
    search="search",
)
```

**Parameters:**

- `page_size`
- `cursor`
- `search`

</details>

<details><summary><code>client.assets.create(...)</code></summary>

`POST /v1/assets`

Upload Asset

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.assets.create(
    asset="asset",
    name="podcast-intro.mp3",
)
```

</details>

<details><summary><code>client.assets.get(...)</code></summary>

`GET /v1/assets/{asset_id}`

Get Asset

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.assets.get(
    asset_id="5xM2KqOnZyce22SPZ9d4",
)
```

**Parameters:**

- `asset_id` (required)

</details>

<details><summary><code>client.assets.delete(...)</code></summary>

`DELETE /v1/assets/{asset_id}`

Delete Asset

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.assets.delete(
    asset_id="5xM2KqOnZyce22SPZ9d4",
)
```

**Parameters:**

- `asset_id` (required)

</details>

<details><summary><code>client.reception.assets.list(...)</code></summary>

`GET /v1/reception/assets`

Get All Assets

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.assets.list(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.assets.create(...)</code></summary>

`POST /v1/reception/assets`

Create Asset

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.assets.create(
    xi_workspace_id="xi-workspace-id",
    name="mollit qui",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.assets.get(...)</code></summary>

`GET /v1/reception/assets/{asset_id}`

Get Asset

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.assets.get(
    asset_id="asset_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `asset_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.assets.update(...)</code></summary>

`PUT /v1/reception/assets/{asset_id}`

Update Asset

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.assets.update(
    asset_id="asset_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `asset_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.assets.delete(...)</code></summary>

`DELETE /v1/reception/assets/{asset_id}`

Delete Asset

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.assets.delete(
    asset_id="asset_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `asset_id` (required)
- `xi_workspace_id` (required)

</details>

## UsageClient

<details><summary><code>client.workspace.usage.get_usage_by_product_over_time(...)</code></summary>

`POST /v1/workspace/analytics/query/usage-by-product-over-time`

Get Workspace Usage

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.usage.get_usage_by_product_over_time(
    start_time=2100293633169404.2,
    end_time=2147618165437196.2,
    time_zone="UTC",
)
```

</details>

<details><summary><code>client.workspace.usage.get_usage(...)</code></summary>

`POST /v1/workspace/analytics/usage`

Get Workspace Cost Usage

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.usage.get_usage(
    start_time=3232766387114308,
    end_time=506598528618491.06,
    interval_seconds=4234032060393600,
)
```

</details>

<details><summary><code>client.reception.workspaces.usage.list(...)</code></summary>

`GET /v1/reception/reseller/workspaces/usage`

List Reseller Workspaces Usage

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.usage.list(
    start_unix=4,
    end_unix=1,
    cursor="cursor",
    page_size=50,
)
```

**Parameters:**

- `start_unix` (required)
- `end_unix` (required)
- `cursor`
- `page_size`

</details>

<details><summary><code>client.reception.workspaces.usage.get(...)</code></summary>

`GET /v1/reception/reseller/workspaces/{workspace_id}/usage`

Get Reseller Workspace Usage

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.usage.get(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
    start_unix=7,
    end_unix=6,
)
```

**Parameters:**

- `workspace_id` (required)
- `start_unix` (required)
- `end_unix` (required)

</details>

## RequestsClient

<details><summary><code>client.workspace.analytics.requests.get(...)</code></summary>

`POST /v1/workspace/analytics/requests`

List Api Requests

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.workspace.analytics.requests.get()
```

</details>

## ServicesClient

<details><summary><code>client.reception.services.list(...)</code></summary>

`GET /v1/reception/services`

Get All Services

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ReceptionServiceKind

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.services.list(
    xi_workspace_id="xi-workspace-id",
    staff_id="staff_id",
    asset_id="asset_id",
    is_active=True,
    kind="classic",
)
```

**Parameters:**

- `xi_workspace_id` (required)
- `staff_id`
- `asset_id`
- `is_active`
- `kind`

</details>

<details><summary><code>client.reception.services.create(...)</code></summary>

`POST /v1/reception/services`

Create Service

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.services.create(
    xi_workspace_id="xi-workspace-id",
    intake_questions=[
        {
            "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "label": "amet occae"
        }
    ],
    name="enim ",
    variants=[
        {
            "id": "variant_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "duration_minutes": 60
        }
    ],
    buffer_minutes=15,
    add_ons=[
        {
            "id": "addon_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "name": "aliquip adip",
            "add_duration_minutes": 10,
            "add_price": 5
        }
    ],
    advance_booking_minutes=10080,
    travel_minutes=15,
    promotions=[
        {
            "id": "promo_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "name": "in ex",
            "promotional_price": 35,
            "start_date": "2026-12-01",
            "end_date": "2026-12-31"
        }
    ],
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.services.get(...)</code></summary>

`GET /v1/reception/services/{service_id}`

Get Service

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.services.get(
    service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `service_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.services.update(...)</code></summary>

`PUT /v1/reception/services/{service_id}`

Update Service

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.services.update(
    service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    intake_questions=[
        {
            "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "label": "amet occae"
        }
    ],
    variants=[
        {
            "id": "variant_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "duration_minutes": 60
        }
    ],
    buffer_minutes=15,
    add_ons=[
        {
            "id": "addon_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "name": "aliquip adip",
            "add_duration_minutes": 10,
            "add_price": 5
        }
    ],
    advance_booking_minutes=10080,
    travel_minutes=15,
    promotions=[
        {
            "id": "promo_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "name": "in ex",
            "promotional_price": 35,
            "start_date": "2026-12-01",
            "end_date": "2026-12-31"
        }
    ],
)
```

**Parameters:**

- `service_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.services.delete(...)</code></summary>

`DELETE /v1/reception/services/{service_id}`

Delete Service

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.services.delete(
    service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `service_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.services.confirm_update(...)</code></summary>

`POST /v1/reception/services/{service_id}/confirm-update`

Confirm Service Update

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.services.confirm_update(
    service_id="service_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    reprice=True,
    intake_questions=[
        {
            "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "label": "amet occae"
        }
    ],
    variants=[
        {
            "id": "variant_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "duration_minutes": 60
        }
    ],
    buffer_minutes=15,
    add_ons=[
        {
            "id": "addon_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "name": "aliquip adip",
            "add_duration_minutes": 10,
            "add_price": 5
        }
    ],
    advance_booking_minutes=10080,
    travel_minutes=15,
    promotions=[
        {
            "id": "promo_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "name": "in ex",
            "promotional_price": 35,
            "start_date": "2026-12-01",
            "end_date": "2026-12-31"
        }
    ],
)
```

**Parameters:**

- `service_id` (required)
- `xi_workspace_id` (required)
- `reprice`

</details>

## ProductsClient

<details><summary><code>client.reception.products.list(...)</code></summary>

`GET /v1/reception/products`

Get All Products

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.products.list(
    xi_workspace_id="xi-workspace-id",
    group="group",
    is_active=False,
)
```

**Parameters:**

- `xi_workspace_id` (required)
- `group`
- `is_active`

</details>

<details><summary><code>client.reception.products.create(...)</code></summary>

`POST /v1/reception/products`

Create Product

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.products.create(
    xi_workspace_id="xi-workspace-id",
    intake_questions=[
        {
            "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "label": "amet occae"
        }
    ],
    name="dolore ulla",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.products.get(...)</code></summary>

`GET /v1/reception/products/{product_id}`

Get Product

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.products.get(
    product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `product_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.products.update(...)</code></summary>

`PUT /v1/reception/products/{product_id}`

Update Product

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.products.update(
    product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    intake_questions=[
        {
            "id": "intakeq_4801jx8k3m5n7p9q2r4s6t8v0w2y",
            "label": "amet occae"
        }
    ],
)
```

**Parameters:**

- `product_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.products.delete(...)</code></summary>

`DELETE /v1/reception/products/{product_id}`

Delete Product

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.products.delete(
    product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `product_id` (required)
- `xi_workspace_id` (required)

</details>

## StockClient

<details><summary><code>client.reception.products.stock.set(...)</code></summary>

`PATCH /v1/reception/products/{product_id}/stock`

Update Product Stock

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.products.stock.set(
    product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    on_hand=24,
    expected_on_hand=25,
)
```

**Parameters:**

- `product_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.products.stock.adjust(...)</code></summary>

`POST /v1/reception/products/{product_id}/stock/adjust`

Adjust Product Stock

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.products.stock.adjust(
    product_id="product_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    delta=-2,
)
```

**Parameters:**

- `product_id` (required)
- `xi_workspace_id` (required)

</details>

## StaffClient

<details><summary><code>client.reception.staff.list(...)</code></summary>

`GET /v1/reception/staff`

Get All Staff

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.staff.list(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.staff.create(...)</code></summary>

`POST /v1/reception/staff`

Create Staff Member

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.staff.create(
    xi_workspace_id="xi-workspace-id",
    name="tempor et quis",
    email="jane@example.com",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.staff.get(...)</code></summary>

`GET /v1/reception/staff/{staff_id}`

Get Staff Member

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.staff.get(
    staff_id="staff_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `staff_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.staff.update(...)</code></summary>

`PUT /v1/reception/staff/{staff_id}`

Update Staff Member

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.staff.update(
    staff_id="staff_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    email="jane@example.com",
)
```

**Parameters:**

- `staff_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.staff.delete(...)</code></summary>

`DELETE /v1/reception/staff/{staff_id}`

Delete Staff Member

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.staff.delete(
    staff_id="staff_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `staff_id` (required)
- `xi_workspace_id` (required)

</details>

## ReceptionistsClient

<details><summary><code>client.reception.receptionists.list(...)</code></summary>

`GET /v1/reception/customer-facing-agents`

List Receptionists

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.list(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.receptionists.update(...)</code></summary>

`PATCH /v1/reception/customer-facing-agents/{agent_id}`

Update Receptionist

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.update(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    config={
        "voice_id": "21m00Tcm4TlvDq8ikWAM",
        "first_message": "Hi, thanks for calling Bloom Salon! How can I help you today?"
    },
    widget={
        "orb_color_1": "#2792dc",
        "orb_color_2": "#9ce6e6",
        "variant": "tiny",
        "placement": "top-left",
        "dismissible": False
    },
)
```

**Parameters:**

- `agent_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.receptionists.activate(...)</code></summary>

`POST /v1/reception/customer-facing-agents/{agent_id}/activate`

Activate Receptionist

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.activate(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `agent_id` (required)
- `xi_workspace_id` (required)

</details>

## TransferRulesClient

<details><summary><code>client.reception.receptionists.transfer_rules.create(...)</code></summary>

`POST /v1/reception/customer-facing-agents/{agent_id}/transfer-rules`

Add Transfer Rule

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.transfer_rules.create(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    label="dolor sit ",
    phone_number="cupidatat aute",
    condition="cupidatat v",
)
```

**Parameters:**

- `agent_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.receptionists.transfer_rules.update(...)</code></summary>

`PUT /v1/reception/customer-facing-agents/{agent_id}/transfer-rules/{rule_id}`

Update Transfer Rule

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.transfer_rules.update(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    rule_id="transferrule_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    label="adipi",
    phone_number="Ut cons",
    condition="do in",
)
```

**Parameters:**

- `agent_id` (required)
- `rule_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.receptionists.transfer_rules.delete(...)</code></summary>

`DELETE /v1/reception/customer-facing-agents/{agent_id}/transfer-rules/{rule_id}`

Delete Transfer Rule

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.receptionists.transfer_rules.delete(
    agent_id="agent_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    rule_id="transferrule_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `agent_id` (required)
- `rule_id` (required)
- `xi_workspace_id` (required)

</details>

## PronunciationRulesClient

<details><summary><code>client.reception.pronunciation_rules.get(...)</code></summary>

`GET /v1/reception/pronunciation-rules`

Get Pronunciation Rules

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.pronunciation_rules.get(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.pronunciation_rules.set(...)</code></summary>

`PUT /v1/reception/pronunciation-rules`

Set Pronunciation Rules

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.pronunciation_rules.set(
    xi_workspace_id="xi-workspace-id",
    rules=[
        {
            "word": "minim elit",
            "pronunciation": "suntLorem nisi"
        }
    ],
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

## HolidaysClient

<details><summary><code>client.reception.holidays.list(...)</code></summary>

`GET /v1/reception/holidays`

Get All Holidays

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import TimeOffType

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.holidays.list(
    xi_workspace_id="xi-workspace-id",
    start_unix=2,
    end_unix=0,
    time_off_type="staff",
    resource_id="resource_id",
    location_id="location_id",
)
```

**Parameters:**

- `xi_workspace_id` (required)
- `start_unix`
- `end_unix`
- `time_off_type`
- `resource_id`
- `location_id`

</details>

<details><summary><code>client.reception.holidays.create(...)</code></summary>

`POST /v1/reception/holidays`

Create Holiday

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.holidays.create(
    xi_workspace_id="xi-workspace-id",
    name="Christmas Eve",
    start_date={
        "year": 2026,
        "month": 12,
        "day": 25
    },
    end_date={
        "year": 2026,
        "month": 12,
        "day": 25
    },
    override_hours=[
        {
            "start_hour": 9,
            "start_minute": 1,
            "end_hour": 17,
            "end_minute": 30
        }
    ],
    time_off_type="staff",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.holidays.get(...)</code></summary>

`GET /v1/reception/holidays/{holiday_id}`

Get Holiday

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.holidays.get(
    holiday_id="holiday_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `holiday_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.holidays.update(...)</code></summary>

`PUT /v1/reception/holidays/{holiday_id}`

Update Holiday

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.holidays.update(
    holiday_id="holiday_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    name="Christmas Eve",
    start_date={
        "year": 2026,
        "month": 12,
        "day": 25
    },
    end_date={
        "year": 2026,
        "month": 12,
        "day": 25
    },
    override_hours=[
        {
            "start_hour": 9,
            "start_minute": 1,
            "end_hour": 17,
            "end_minute": 30
        }
    ],
)
```

**Parameters:**

- `holiday_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.holidays.delete(...)</code></summary>

`DELETE /v1/reception/holidays/{holiday_id}`

Delete Holiday

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.holidays.delete(
    holiday_id="holiday_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `holiday_id` (required)
- `xi_workspace_id` (required)

</details>

## LocationsClient

<details><summary><code>client.reception.locations.list(...)</code></summary>

`GET /v1/reception/locations`

List Locations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.locations.list(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.locations.create(...)</code></summary>

`POST /v1/reception/locations`

Create Location

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.locations.create(
    xi_workspace_id="xi-workspace-id",
    name="proiden",
    max_concurrent_appointments=3,
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.locations.get(...)</code></summary>

`GET /v1/reception/locations/{location_id}`

Get Location

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.locations.get(
    location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `location_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.locations.update(...)</code></summary>

`PUT /v1/reception/locations/{location_id}`

Update Location

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.locations.update(
    location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
    max_concurrent_appointments=3,
)
```

**Parameters:**

- `location_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.locations.delete(...)</code></summary>

`DELETE /v1/reception/locations/{location_id}`

Delete Location

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.locations.delete(
    location_id="location_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `location_id` (required)
- `xi_workspace_id` (required)

</details>

## BusinessProfileClient

<details><summary><code>client.reception.business_profile.get(...)</code></summary>

`GET /v1/reception/agent-info`

Get Business Profile

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.business_profile.get(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.business_profile.update(...)</code></summary>

`PUT /v1/reception/agent-info`

Update Business Profile

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.business_profile.update(
    xi_workspace_id="xi-workspace-id",
    business_name="Bloom Salon",
    business_description="A hair salon offering cuts, color and styling.",
    timezone="America/New_York",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

## KnowledgeSourcesClient

<details><summary><code>client.reception.knowledge_sources.list(...)</code></summary>

`GET /v1/reception/knowledge-sources`

List Knowledge Sources

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.knowledge_sources.list(
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.knowledge_sources.upload(...)</code></summary>

`POST /v1/reception/knowledge-sources`

Upload Knowledge Source

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.knowledge_sources.upload(
    xi_workspace_id="xi-workspace-id",
    file="file",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.knowledge_sources.get(...)</code></summary>

`GET /v1/reception/knowledge-sources/{source_id}`

Get Knowledge Source

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.knowledge_sources.get(
    source_id="ksource_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `source_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.knowledge_sources.delete(...)</code></summary>

`DELETE /v1/reception/knowledge-sources/{source_id}`

Delete Knowledge Source

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.knowledge_sources.delete(
    source_id="ksource_4801jx8k3m5n7p9q2r4s6t8v0w2y",
    xi_workspace_id="xi-workspace-id",
)
```

**Parameters:**

- `source_id` (required)
- `xi_workspace_id` (required)

</details>

<details><summary><code>client.reception.knowledge_sources.add_url(...)</code></summary>

`POST /v1/reception/knowledge-sources/urls`

Add Url Source

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.knowledge_sources.add_url(
    xi_workspace_id="xi-workspace-id",
    url="https://example.com",
)
```

**Parameters:**

- `xi_workspace_id` (required)

</details>

## BillingPeriodsClient

<details><summary><code>client.reception.workspaces.billing_periods.list(...)</code></summary>

`GET /v1/reception/reseller/workspaces/billing-periods`

List Reseller Workspaces Billing Periods

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.billing_periods.list(
    periods=10,
    ended_after_unix=6,
    cursor="cursor",
    page_size=50,
)
```

**Parameters:**

- `periods`
- `ended_after_unix`
- `cursor`
- `page_size`

</details>

<details><summary><code>client.reception.workspaces.billing_periods.get(...)</code></summary>

`GET /v1/reception/reseller/workspaces/{workspace_id}/billing-periods`

Get Reseller Workspace Billing Periods

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.billing_periods.get(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
    periods=10,
    ended_after_unix=0,
)
```

**Parameters:**

- `workspace_id` (required)
- `periods`
- `ended_after_unix`

</details>

## WorkspacesClient

<details><summary><code>client.reception.workspaces.list(...)</code></summary>

`GET /v1/reception/reseller/workspaces`

List Reseller Workspaces

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ResellerWorkspaceSort

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.list(
    cursor="cursor",
    page_size=50,
    search="search",
    sort="newest",
)
```

**Parameters:**

- `cursor`
- `page_size`
- `search`
- `sort`

</details>

<details><summary><code>client.reception.workspaces.create(...)</code></summary>

`POST /v1/reception/reseller/workspaces`

Create Reseller Workspace

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.create(
    business_name="business_name",
    members=[
        {
            "email": "sam@example.com"
        }
    ],
)
```

</details>

<details><summary><code>client.reception.workspaces.update(...)</code></summary>

`PATCH /v1/reception/reseller/workspaces/{workspace_id}`

Update Reseller Workspace

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.update(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.workspaces.delete(...)</code></summary>

`DELETE /v1/reception/reseller/workspaces/{workspace_id}`

Soft Delete Reseller Workspace

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.delete(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.workspaces.complete_onboarding(...)</code></summary>

`POST /v1/reception/reseller/workspaces/{workspace_id}/complete-onboarding`

Complete Reseller Workspace Onboarding

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.complete_onboarding(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

## TeamClient

<details><summary><code>client.reception.workspaces.team.get(...)</code></summary>

`GET /v1/reception/reseller/workspaces/{workspace_id}/team`

Get Reseller Workspace Team

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.team.get(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.workspaces.team.invite(...)</code></summary>

`POST /v1/reception/reseller/workspaces/{workspace_id}/team/invites`

Invite Reseller Workspace Member

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import CreateTeamInviteRequest

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.team.invite(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
    request=CreateTeamInviteRequest(
        email="sam@example.com"
    ),
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.workspaces.team.resend_invite(...)</code></summary>

`POST /v1/reception/reseller/workspaces/{workspace_id}/team/invites/resend`

Resend Reseller Workspace Invite

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.team.resend_invite(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
    email="email",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.workspaces.team.revoke_invite(...)</code></summary>

`POST /v1/reception/reseller/workspaces/{workspace_id}/team/invites/revoke`

Revoke Reseller Workspace Invite

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.team.revoke_invite(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
    email="email",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.workspaces.team.remove_member(...)</code></summary>

`DELETE /v1/reception/reseller/workspaces/{workspace_id}/team/members/{user_id}`

Remove Reseller Workspace Member

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.workspaces.team.remove_member(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
    user_id="user_id",
)
```

**Parameters:**

- `workspace_id` (required)
- `user_id` (required)

</details>

## SubscriptionsClient

<details><summary><code>client.reception.subscriptions.assign(...)</code></summary>

`POST /v1/reception/reseller/workspaces/{workspace_id}/subscription`

Assign Reseller Tier

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.subscriptions.assign(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
    tier_id="tier_id",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.subscriptions.change(...)</code></summary>

`PATCH /v1/reception/reseller/workspaces/{workspace_id}/subscription`

Change Reseller Tier

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.subscriptions.change(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
    tier_id="tier_id",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.subscriptions.unassign(...)</code></summary>

`DELETE /v1/reception/reseller/workspaces/{workspace_id}/subscription`

Unassign Reseller Tier

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.subscriptions.unassign(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.subscriptions.restore(...)</code></summary>

`POST /v1/reception/reseller/workspaces/{workspace_id}/subscription/restore`

Restore Reseller Subscription

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.subscriptions.restore(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

<details><summary><code>client.reception.subscriptions.cancel_pending_downgrade(...)</code></summary>

`POST /v1/reception/reseller/workspaces/{workspace_id}/subscription/cancel-downgrade`

Cancel Reseller Pending Downgrade

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.subscriptions.cancel_pending_downgrade(
    workspace_id="3f2c9a7e1b4d4c8e9a6f0b2d5e7c1a93",
)
```

**Parameters:**

- `workspace_id` (required)

</details>

## TiersClient

<details><summary><code>client.reception.tiers.list(...)</code></summary>

`GET /v1/reception/reseller/tier-ladder`

List Reseller Tiers

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.tiers.list()
```

</details>

## EmailBrandingClient

<details><summary><code>client.reception.email_branding.get(...)</code></summary>

`GET /v1/reception/reseller/email-branding`

Get Reseller Email Branding

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.email_branding.get()
```

</details>

<details><summary><code>client.reception.email_branding.update(...)</code></summary>

`PUT /v1/reception/reseller/email-branding`

Update Reseller Email Branding

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.email_branding.update()
```

</details>

## WelcomeEmailClient

<details><summary><code>client.reception.welcome_email.get(...)</code></summary>

`GET /v1/reception/reseller/welcome-email`

Get Reseller Welcome Email

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import GetLanguage

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.welcome_email.get(
    language="en",
)
```

**Parameters:**

- `language`

</details>

<details><summary><code>client.reception.welcome_email.update(...)</code></summary>

`PUT /v1/reception/reseller/welcome-email`

Update Reseller Welcome Email

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import UpdateLanguage

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.welcome_email.update(
    language="en",
)
```

**Parameters:**

- `language`

</details>

<details><summary><code>client.reception.welcome_email.reset(...)</code></summary>

`POST /v1/reception/reseller/welcome-email/reset`

Reset Reseller Welcome Email

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment
from elevenlabs.types import ResetLanguage

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.welcome_email.reset(
    language="en",
)
```

**Parameters:**

- `language`

</details>

## BillingClient

<details><summary><code>client.reception.billing.list_invoices(...)</code></summary>

`GET /v1/reception/reseller/billing/invoices`

List Reseller Invoices

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.billing.list_invoices(
    cursor="cursor",
    page_size=25,
)
```

**Parameters:**

- `cursor`
- `page_size`

</details>

<details><summary><code>client.reception.billing.get_invoice(...)</code></summary>

`GET /v1/reception/reseller/billing/invoices/{invoice_id}`

Get Reseller Invoice

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.billing.get_invoice(
    invoice_id="in_1QzX8vLkdIwHu7ix3Bv0Wy2d",
)
```

**Parameters:**

- `invoice_id` (required)

</details>

<details><summary><code>client.reception.billing.list_upcoming_payments(...)</code></summary>

`GET /v1/reception/reseller/billing/upcoming`

List Reseller Upcoming Payments

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.billing.list_upcoming_payments()
```

</details>

## BulkOperationsClient

<details><summary><code>client.reception.bulk_operations.list(...)</code></summary>

`GET /v1/reception/reseller/bulk-operations`

List Reseller Bulk Operations

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.bulk_operations.list(
    cursor="cursor",
    page_size=20,
)
```

**Parameters:**

- `cursor`
- `page_size`

</details>

<details><summary><code>client.reception.bulk_operations.create(...)</code></summary>

`POST /v1/reception/reseller/bulk-operations`

Create Reseller Bulk Operation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.bulk_operations.create(
    operation="operation",
    idempotency_key="idempotency_key",
    rows=[
        {}
    ],
)
```

</details>

<details><summary><code>client.reception.bulk_operations.get(...)</code></summary>

`GET /v1/reception/reseller/bulk-operations/{batch_id}`

Get Reseller Bulk Operation

#### 🔌 Usage

```python
from elevenlabs import ElevenLabs
from elevenlabs.environment import ElevenLabsEnvironment

client = ElevenLabs(
    environment=ElevenLabsEnvironment.PRODUCTION,
)
client.reception.bulk_operations.get(
    batch_id="batch_id",
)
```

**Parameters:**

- `batch_id` (required)

</details>
