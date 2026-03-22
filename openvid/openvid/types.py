from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Segment:
    start: float  # seconds
    end: float    # seconds
    text: str


@dataclass
class TranscriptionResult:
    text: str
    segments: List[Segment]
    language: Optional[str] = None
    duration: Optional[float] = None
    source_url: Optional[str] = None
    platform: Optional[str] = None
