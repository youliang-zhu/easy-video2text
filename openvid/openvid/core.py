import os
import subprocess
import tempfile
from typing import Optional

from .types import TranscriptionResult
from .resolvers import get_resolver_for_url
from .models.whisper_local import WhisperLocalTranscriber


def _download_video_with_ytdlp(input_url: str, output_dir: str) -> str:
    """Download a video (or audio) using yt-dlp and return the local file path."""
    out_tpl = os.path.join(output_dir, "video.%(ext)s")

    cmd = [
        "yt-dlp",
        "-f",
        "bestaudio/best",  # audio is enough for transcription
        "-o",
        out_tpl,
        input_url,
    ]
    subprocess.check_call(cmd)

    for name in os.listdir(output_dir):
        if name.startswith("video."):
            return os.path.join(output_dir, name)

    raise RuntimeError("Downloaded video file not found")


def transcribe_from_url(
    url: str,
    *,
    platform: Optional[str] = None,
    whisper_model: str = "small",
    device: Optional[str] = None,
) -> TranscriptionResult:
    """Given a video page URL, download it and transcribe audio with local Whisper."""
    resolver = get_resolver_for_url(url)
    if resolver is None:
        resolved_url = url
        resolved_platform = platform or "unknown"
    else:
        resolved_url = resolver.resolve(url)
        resolved_platform = platform or resolver.__class__.__name__.replace("Resolver", "").lower()

    with tempfile.TemporaryDirectory() as tmpdir:
        video_path = _download_video_with_ytdlp(resolved_url, tmpdir)

        transcriber = WhisperLocalTranscriber(model_name=whisper_model, device=device)
        result = transcriber.transcribe_file(
            video_path,
            source_url=url,
            platform=resolved_platform,
        )

    return result
