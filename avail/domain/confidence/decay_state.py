from dataclasses import dataclass
from datetime import datetime
from typing import List

from .decay import DecayProfile, DecayStatus


@dataclass(frozen=True)
class ConfidenceDecayState:
    """
    Represents the system's assessment of how time has affected confidence.

    This class contains no logic.
    """

    profile: DecayProfile
    status: DecayStatus
    last_reaffirmed_at: datetime
    drivers: List[str]

