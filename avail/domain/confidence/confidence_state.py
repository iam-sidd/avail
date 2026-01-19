from dataclasses import dataclass
from datetime import datetime
from typing import List

from .enums import ConfidenceBand
from .confidence_event import ConfidenceEvent
from .memory_signal import MemorySignal

from typing import Optional
from .decay_state import ConfidenceDecayState


@dataclass(frozen=True)
class ConfidenceState:
    """
    Snapshot of the system's epistemic certainty for a specific decision context.

    ConfidenceState answers:
    \"How confident is the system in its own reasoning, right now, and why?\"
    """

    confidence_id: str

    # Scope
    player_id: str
    decision_context_id: str
    as_of: datetime

    # Baseline system confidence
    baseline_band: ConfidenceBand
    baseline_drivers: List[str]

    # Human input (event history)
    confidence_events: List[ConfidenceEvent]

    # Memory / path dependence
    memory_signals: List[MemorySignal]
    
    #Decay 
    decay_state: Optional[ConfidenceDecayState] = None


