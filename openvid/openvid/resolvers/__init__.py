from typing import List, Optional

from .base import VideoResolver
from .bilibili import BilibiliResolver


_RESOLVERS: List[VideoResolver] = [
    BilibiliResolver(),
    # TODO: add XiaohongshuResolver and others here
]


def get_resolver_for_url(url: str) -> Optional[VideoResolver]:
    for resolver in _RESOLVERS:
        if resolver.can_handle(url):
            return resolver
    return None
