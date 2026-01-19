import uuid
from typing import Dict, Any

from avail.domain.decision_context import DecisionContext


class InMemoryDecisionRepository:
    def __init__(self):
        self._store: Dict[str, Dict[str, Any]] = {}

    # New application-layer contract
    def save_decision(self, *, context: DecisionContext, explanation: dict) -> str:
        decision_id = str(uuid.uuid4())

        self._store[decision_id] = {
            "context": context,
            "explanation": explanation,
        }

        return decision_id

    # Backward-compatible (optional, but safe)
    def save(self, decision: DecisionContext) -> str:
        decision_id = str(uuid.uuid4())
        self._store[decision_id] = {
            "context": decision,
            "explanation": None,
        }
        return decision_id

    def get(self, decision_id: str):
        return self._store[decision_id]
