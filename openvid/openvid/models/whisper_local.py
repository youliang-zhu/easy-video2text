from typing import List, Optional

import whisper

from ..types import Segment, TranscriptionResult


class WhisperLocalTranscriber:
    """Local Whisper wrapper using the openai-whisper Python package."""

    def __init__(self, model_name: str = "small", device: Optional[str] = None):
        # device can be "cuda" or "cpu"; if None, whisper will choose.
        self.model = whisper.load_model(model_name, device=device)

    def transcribe_file(
        self,
        filepath: str,
        *,
        source_url: Optional[str] = None,
        platform: Optional[str] = None,
    ) -> TranscriptionResult:
        result = self.model.transcribe(filepath, verbose=False)

        text = (result.get("text") or "").strip()
        language = result.get("language")

        segments: List[Segment] = []
        for seg in result.get("segments", []):
            segments.append(
                Segment(
                    start=float(seg.get("start", 0.0)),
                    end=float(seg.get("end", 0.0)),
                    text=str(seg.get("text", "")).strip(),
                )
            )

        duration = None
        if "duration" in result:
            try:
                duration = float(result["duration"])
            except (TypeError, ValueError):
                duration = None

        return TranscriptionResult(
            text=text,
            segments=segments,
            language=language,
            duration=duration,
            source_url=source_url,
            platform=platform,
        )
