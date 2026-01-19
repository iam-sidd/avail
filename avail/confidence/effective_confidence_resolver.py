from typing import List

from avail.domain.confidence.enums import ConfidenceBand
from avail.domain.confidence.decay import DecayStatus
from avail.domain.confidence.effective_confidence import EffectiveConfidence
from avail.domain.confidence.confidence_state import ConfidenceState


def resolve_effective_confidence_from_decay(
    state: ConfidenceState,
) -> EffectiveConfidence:
    """
    Resolves effective confidence by applying decay effects only.

    Memory and human adjustments are intentionally excluded.
    """

    band = state.baseline_band
    drivers: List[str] = list(state.baseline_drivers)

    if state.decay_state is None:
        drivers.append("No decay assessment applied")
        return EffectiveConfidence(band=band, drivers=drivers)

    if state.decay_state.status == DecayStatus.FRESH:
        drivers.extend(state.decay_state.drivers)
        return EffectiveConfidence(band=band, drivers=drivers)

    if state.decay_state.status == DecayStatus.AGING:
        drivers.extend(state.decay_state.drivers)
        if band == ConfidenceBand.HIGH:
            return EffectiveConfidence(
                band=ConfidenceBand.MEDIUM,
                drivers=drivers,
            )
        return EffectiveConfidence(band=band, drivers=drivers)

    if state.decay_state.status == DecayStatus.STALE:
        drivers.extend(state.decay_state.drivers)
        if band == ConfidenceBand.HIGH:
            return EffectiveConfidence(
                band=ConfidenceBand.MEDIUM,
                drivers=drivers,
            )
        if band == ConfidenceBand.MEDIUM:
            return EffectiveConfidence(
                band=ConfidenceBand.LOW,
                drivers=drivers,
            )
        return EffectiveConfidence(band=band, drivers=drivers)

    return EffectiveConfidence(band=band, drivers=drivers)

