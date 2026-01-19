from datetime import datetime
from typing import List, Optional
import uuid

from avail.domain.confidence.confidence_state import ConfidenceState
from avail.domain.confidence.confidence_event import ConfidenceEvent
from avail.domain.confidence.memory_signal import MemorySignal
from avail.domain.confidence.evidence_state import BaselineConfidenceEvidence
from avail.confidence.baseline_evaluator import evaluate_baseline_confidence
from avail.domain.confidence.decay_state import ConfidenceDecayState


def build_confidence_state_from_baseline(
    *,
    player_id: str,
    decision_context_id: str,
    evidence: BaselineConfidenceEvidence,
    decay_state: Optional[ConfidenceDecayState] = None,
    as_of: datetime | None = None,
) -> ConfidenceState:
    """
    Constructs a ConfidenceState using baseline system confidence only.

    Human adjustments, memory effects, and decay are intentionally excluded.
    """

    if as_of is None:
        as_of = datetime.utcnow()

    baseline_band, baseline_drivers = evaluate_baseline_confidence(evidence)

    return ConfidenceState(
        confidence_id=str(uuid.uuid4()),
        player_id=player_id,
        decision_context_id=decision_context_id,
        as_of=as_of,
        baseline_band=baseline_band,
        baseline_drivers=baseline_drivers,
        confidence_events=[],  # no human input yet
        memory_signals=[],     # no memory yet
        decay_state=decay_state,
    )

