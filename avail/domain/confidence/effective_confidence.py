from dataclasses import dataclass
from typing import List

from .enums import ConfidenceBand


@dataclass(frozen=True)
class EffectiveConfidence:
    """
    Derived view of confidence after accounting for decay (and later: memory, human input).

    This does NOT replace baseline confidence.
    """

    band: ConfidenceBand
    drivers: List[str]

