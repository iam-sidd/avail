from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class RecoveryWindow:
    days: int
    quality: str                  # Good / Moderate / Poor
    disruptions: List[str]        # Travel, Training, Media, etc.

