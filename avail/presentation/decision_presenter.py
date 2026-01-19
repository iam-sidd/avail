from typing import List, Dict, Any


def present_decision(
    *,
    decision: Dict[str, Any],
    explanation: Dict[str, Any],
    overrides: List[Dict[str, Any]] | None = None,
) -> Dict[str, Any]:
    """
    Shapes a decision, its explanation, and overrides
    into a human-readable response structure.

    This function contains NO logic.
    """

    return {
        "decision": {
            "id": decision["decision_id"],
            "player_id": decision["player_id"],
            "match_id": decision["match_id"],
            "availability": decision["availability"],
            "rule_version": decision["rule_version"],
            "decided_at": decision["created_at"],
        },

        "summary": explanation["summary"],

        "current_load": explanation["current_load"],

        "constraints": explanation["constraints"],

        "forward_outlook": explanation["forward_impact"],

        "risks": explanation.get("risks", []),

        "overrides": [
            {
                "override_id": o["override_id"],
                "overridden_by": o["overridden_by"],
                "reason": o["reason"],
                "acknowledged_risks": o["acknowledged_risks"],
                "overridden_at": o["created_at"],
            }
            for o in (overrides or [])
        ],
    }
