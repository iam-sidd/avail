from typing import Dict, Any, List


def decision_narrative(
    *,
    decision: Dict[str, Any],
    explanation: Dict[str, Any],
    overrides: List[Dict[str, Any]] | None = None,
) -> str:
    """
    Produces a human-readable decision narrative.

    This function:
    - contains NO business logic
    - performs NO inference
    - only translates existing facts into text
    """

    lines: List[str] = []

    # -------------------------
    # Header
    # -------------------------
    lines.append("AVAIL Decision Summary")
    lines.append("-" * 22)
    lines.append(f"Player: {decision['player_id']}")
    lines.append(f"Match: {decision['match_id']}")
    lines.append(f"Availability: {decision['availability']}")
    lines.append(f"Rule version: {decision['rule_version']}")
    lines.append("")

    # -------------------------
    # Why this decision
    # -------------------------
    lines.append("Why this decision:")
    for item in explanation["current_load"]:
        lines.append(f"- {item}")
    lines.append("")

    # -------------------------
    # Constraints
    # -------------------------
    if explanation["constraints"]:
        lines.append("Constraints considered:")
        for c in explanation["constraints"]:
            lines.append(f"- {c}")
        lines.append("")

    # -------------------------
    # Forward outlook
    # -------------------------
    lines.append("Looking ahead:")
    for outlook in explanation["forward_impact"]:
        lines.append(f"- {outlook}")
    lines.append("")

    # -------------------------
    # Overrides (if any)
    # -------------------------
    if overrides:
        lines.append("Human overrides:")
        for o in overrides:
            lines.append(f"- Overridden by: {o['overridden_by']}")
            lines.append(f"  Reason: {o['reason']}")
            if o.get("acknowledged_risks"):
                lines.append("  Acknowledged risks:")
                for r in o["acknowledged_risks"]:
                    lines.append(f"  - {r}")
        lines.append("")

    return "\n".join(lines)
