from dataclasses import dataclass
from typing import List

from .escalation import EscalationLevel


@dataclass(frozen=True)
class EscalationContext:
    """
    Represents a mandatory human discussion requirement.

    Escalation never decides outcomes.
    """

    level: EscalationLevel
    reasons: List[str]
    questions: List[str]

