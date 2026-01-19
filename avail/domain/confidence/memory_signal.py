from dataclasses import dataclass
from datetime import datetime
from typing import List

from .enums import MemorySignalType


@dataclass(frozen=True)
class MemorySignal:
    """
    Represents an unresolved historical pattern that affects confidence.

    Memory signals:
    - do not encode outcomes
    - do not change risk
    - only reduce certainty
    """

    signal_type: MemorySignalType

    # Temporal bounds
    first_observed_at: datetime
    last_observed_at: datetime

    # Qualitative strength indicator (no numbers yet)
    signal_strength: str  # e.g. "weak", "moderate", "strong"

    # Human-readable explanation
    drivers: List[str]

