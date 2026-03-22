from abc import ABC, abstractmethod


class VideoResolver(ABC):
    """Abstract base class for platform-specific video URL resolvers."""

    @abstractmethod
    def can_handle(self, url: str) -> bool:
        """Return True if this resolver can handle the given URL."""
        raise NotImplementedError

    @abstractmethod
    def resolve(self, url: str) -> str:
        """Return a URL suitable for downloading with yt-dlp or similar tools."""
        raise NotImplementedError
