from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from .enums import ConfidenceDeltaDirection


@dataclass(frozen=True)
class ConfidenceEvent:
    """
    Immutable human assertion that adjusts system confidence.

    This does NOT change:
    - risk
    - load
    - decisions

    It only modifies epistemic certainty, temporarily.
    """

    confidence_event_id: str

    # Scope
    player_id: str
    decision_context_id: str

    # Provenance
    actor_id: str
    actor_role: str

    # Adjustment
    delta_direction: ConfidenceDeltaDirection
    delta_magnitude: int  # always 1 band in v0.2

    # Justification
    justification: str
    assumption_scope: Optional[str]

    # Time
    timestamp: datetime

