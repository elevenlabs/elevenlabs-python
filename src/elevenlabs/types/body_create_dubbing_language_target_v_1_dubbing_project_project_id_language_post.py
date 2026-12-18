from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .dubbing_voice_settings import DubbingVoiceSettings


class BodyCreateDubbingLanguageTargetV1DubbingProjectProjectIdLanguagePost(BaseModel):
    """BodyCreateDubbingLanguageTargetV1DubbingProjectProjectIdLanguagePost

    :param target_language: BCP-47 language tag to dub the project into (for example, `fr` or `es-MX`). Must be one of the [languages the project's dubbing model supports](https://elevenlabs.io/docs/help-center/product/dubbing/which-languages-are-supported-in-dubbing), and a region-qualified tag must be one of the supported dialects.
    :type target_language: str
    :param voice_settings: Voice settings applied to every speaker in this language. Omit to use the defaults., defaults to None
    :type voice_settings: DubbingVoiceSettings, optional
    :param translations: Enterprise only. Optional translations to use instead of machine translation. A map from each source segment's `external_id` (or its `id`, if you supplied none) to the translated text; every source segment must be covered exactly once. At most 20,000 entries, totaling at most 4 MiB of text. See [Bring your own transcript](https://elevenlabs.io/docs/eleven-api/guides/how-to/dubbing/bring-your-own-transcript)., defaults to None
    :type translations: Dict[str, str], optional
    """

    target_language: str = Field(
        description="BCP-47 language tag to dub the project into (for example, `fr` or `es-MX`). Must be one of the [languages the project's dubbing model supports](https://elevenlabs.io/docs/help-center/product/dubbing/which-languages-are-supported-in-dubbing), and a region-qualified tag must be one of the supported dialects."
    )
    voice_settings: Optional[DubbingVoiceSettings] = Field(
        default=None,
        description="Voice settings applied to every speaker in this language. Omit to use the defaults.",
    )
    translations: Optional[Dict[str, str]] = Field(
        default=None,
        description="Enterprise only. Optional translations to use instead of machine translation. A map from each source segment's `external_id` (or its `id`, if you supplied none) to the translated text; every source segment must be covered exactly once. At most 20,000 entries, totaling at most 4 MiB of text. See [Bring your own transcript](https://elevenlabs.io/docs/eleven-api/guides/how-to/dubbing/bring-your-own-transcript).",
    )
