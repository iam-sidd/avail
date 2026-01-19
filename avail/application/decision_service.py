from typing import Dict, Any

from avail.decision_logic.decision_engine import evaluate_decision
from avail.explainers.decision_explainer import explain_decision


class DecisionService:
    """
    Application-layer service for producing and persisting AVAIL decisions.

    Responsibilities:
    - Execute the decision engine
    - Generate human-readable explanation
    - Persist the decision via a repository
    - Return a stable application response

    This class contains NO business rules.
    """

    def __init__(self, repository):
        self.repository = repository

    def make_decision(
        self,
        *,
        player_id: str,
        match_id: str,
        load_episodes,
        recovery_windows,
        subjective_state,
    ) -> Dict[str, Any]:
        """
        Execute a full AVAIL decision and persist it.

        Returns:
        - decision_id
        - decision_context
        - explanation
        """

        # 1. Core decision evaluation
        context, load_eval = evaluate_decision(
            player_id=player_id,
            match_id=match_id,
            load_episodes=load_episodes,
            recovery_windows=recovery_windows,
            subjective_state=subjective_state,
        )

        # 2. Explanation (pure translation)
        explanation = explain_decision(
            context=context,
            load_eval=load_eval,
        )

        # 3. Persistence (append-only)
        decision_id = self.repository.save_decision(
            context=context,
            explanation=explanation,
        )

        # 4. Stable application response
        return {
            "decision_id": decision_id,
            "context": context,
            "explanation": explanation,
        }
