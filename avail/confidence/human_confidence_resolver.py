from typing import List

from avail.domain.confidence.enums import ConfidenceBand, ConfidenceDeltaDirection
from avail.domain.confidence.effective_confidence import EffectiveConfidence
from avail.domain.confidence.confidence_event import ConfidenceEvent


def apply_human_confidence_events(
    *,
    effective_confidence: EffectiveConfidence,
    events: List[ConfidenceEvent],
) -> EffectiveConfidence:
    """
    Applies human confidence adjustments on top of effective confidence.

    Rules (v0.2):
    - Human input can shift confidence by at most ONE band total
    - Direction is determined by presence of increase/decrease events
    - Humans cannot skip bands or override bounds
    """

    band = effective_confidence.band
    drivers = list(effective_confidence.drivers)

    has_increase = any(
        e.delta_direction == ConfidenceDeltaDirection.INCREASE for e in events
    )
    has_decrease = any(
        e.delta_direction == ConfidenceDeltaDirection.DECREASE for e in events
    )

    # Conflicting signals cancel out
    if has_increase and has_decrease:
        drivers.append("Conflicting human confidence signals; no adjustment applied")
        return EffectiveConfidence(band=band, drivers=drivers)

    if has_increase:
        if band == ConfidenceBand.LOW:
            band = ConfidenceBand.MEDIUM
        elif band == ConfidenceBand.MEDIUM:
            band = ConfidenceBand.HIGH

        drivers.extend(
            f"Confidence increased due to human judgment: {e.justification}"
            for e in events
            if e.delta_direction == ConfidenceDeltaDirection.INCREASE
        )

    elif has_decrease:
        if band == ConfidenceBand.HIGH:
            band = ConfidenceBand.MEDIUM
        elif band == ConfidenceBand.MEDIUM:
            band = ConfidenceBand.LOW

        drivers.extend(
            f"Confidence decreased due to human judgment: {e.justification}"
            for e in events
            if e.delta_direction == ConfidenceDeltaDirection.DECREASE
        )

    return EffectiveConfidence(band=band, drivers=drivers)
