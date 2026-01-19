from datetime import datetime
from typing import List

from avail.domain.confidence.decay import DecayProfile, DecayStatus
from avail.domain.confidence.decay_state import ConfidenceDecayState
from avail.confidence.decay_policy import DECAY_WINDOWS


def evaluate_confidence_decay(
    *,
    profile: DecayProfile,
    last_reaffirmed_at: datetime,
    as_of: datetime,
) -> ConfidenceDecayState:
    """
    Evaluates how time has affected confidence.

    This function:
    - does not change confidence
    - does not apply deltas
    - only classifies aging
    """

    if as_of < last_reaffirmed_at:
        raise ValueError("as_of cannot be earlier than last_reaffirmed_at")

    elapsed = as_of - last_reaffirmed_at
    windows = DECAY_WINDOWS[profile]

    drivers: List[str] = []

    if elapsed >= windows["stale_after"]:
        drivers.append("Confidence assumptions are stale due to time elapsed")
        return ConfidenceDecayState(
            profile=profile,
            status=DecayStatus.STALE,
            last_reaffirmed_at=last_reaffirmed_at,
            drivers=drivers,
        )

    if elapsed >= windows["aging_after"]:
        drivers.append("Confidence assumptions are aging over time")
        return ConfidenceDecayState(
            profile=profile,
            status=DecayStatus.AGING,
            last_reaffirmed_at=last_reaffirmed_at,
            drivers=drivers,
        )

    drivers.append("Confidence assumptions remain fresh")
    return ConfidenceDecayState(
        profile=profile,
        status=DecayStatus.FRESH,
        last_reaffirmed_at=last_reaffirmed_at,
        drivers=drivers,
    )

