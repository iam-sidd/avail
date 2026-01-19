from typing import List

from avail.domain.confidence.enums import ConfidenceBand
from avail.domain.confidence.effective_confidence import EffectiveConfidence
from avail.domain.confidence.memory_signal import MemorySignal


def apply_memory_signals(
    *,
    effective_confidence: EffectiveConfidence,
    memory_signals: List[MemorySignal],
) -> EffectiveConfidence:
    """
    Applies memory-based skepticism to effective confidence.

    v0.2 Rules:
    - Any memory signal caps confidence at MEDIUM
    - Multiple memory signals cap confidence at LOW
    - Memory never increases confidence
    """

    # No memory → no change
    if not memory_signals:
        return effective_confidence

    band = effective_confidence.band
    drivers = list(effective_confidence.drivers)

    drivers.append(
        "Historical patterns introduce additional uncertainty"
    )

    # Aggregate memory drivers
    for signal in memory_signals:
        for d in signal.drivers:
            drivers.append(
                f"Memory signal ({signal.signal_type.value}, {signal.signal_strength}): {d}"
            )

    # Multiple unresolved patterns → strong skepticism
    if len(memory_signals) > 1:
        return EffectiveConfidence(
            band=ConfidenceBand.LOW,
            drivers=drivers,
        )

    # Single memory signal → cap optimism
    if band == ConfidenceBand.HIGH:
        band = ConfidenceBand.MEDIUM

    return EffectiveConfidence(
        band=band,
        drivers=drivers,
    )
