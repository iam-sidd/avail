from avail.domain.confidence.effective_confidence import EffectiveConfidence
from avail.domain.confidence.confidence_state import ConfidenceState
from avail.confidence.effective_confidence_resolver import (
    resolve_effective_confidence_from_decay,
)
from avail.confidence.human_confidence_resolver import (
    apply_human_confidence_events,
)
from avail.confidence.memory_confidence_resolver import (
    apply_memory_signals,
)


def resolve_effective_confidence(
    *,
    confidence_state: ConfidenceState,
) -> EffectiveConfidence:
    """
    Resolves effective confidence by composing all epistemic layers.

    Order (locked for v0.2):
    1. Baseline confidence
    2. Time decay
    3. Human confidence events
    4. Memory-based skepticism
    """

    # Step 1: Baseline + decay
    effective = resolve_effective_confidence_from_decay(confidence_state)

    # Step 2: Human confidence events
    if confidence_state.confidence_events:
        effective = apply_human_confidence_events(
            effective_confidence=effective,
            events=confidence_state.confidence_events,
        )

    # Step 3: Memory skepticism
    if confidence_state.memory_signals:
        effective = apply_memory_signals(
            effective_confidence=effective,
            memory_signals=confidence_state.memory_signals,
        )

    return effective

