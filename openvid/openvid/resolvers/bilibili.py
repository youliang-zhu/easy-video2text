import re

from .base import VideoResolver


class BilibiliResolver(VideoResolver):
    """Very simple resolver that lets yt-dlp handle Bilibili URLs directly."""

    _PATTERN = re.compile(r"https?://(www\.)?bilibili\.com/")

    def can_handle(self, url: str) -> bool:
        return bool(self._PATTERN.search(url))

    def resolve(self, url: str) -> str:
        # MVP: just pass the page URL to yt-dlp and let it figure it out.
        return url
