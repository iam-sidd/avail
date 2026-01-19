from typing import Protocol
from avail.domain.decision_context import DecisionContext


class DecisionRepository(Protocol):
    def save(self, decision: DecisionContext) -> None:
        ...

    def get(self, decision_id: str) -> DecisionContext:
        ...

