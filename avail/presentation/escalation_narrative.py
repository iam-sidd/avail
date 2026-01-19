from avail.domain.escalation.escalation_context import EscalationContext
from avail.domain.escalation.escalation import EscalationLevel


def render_escalation_narrative(
    escalation: EscalationContext,
) -> str:
    """
    Produces human-readable escalation language that supports,
    rather than judges, decision-makers.
    """

    if escalation.level == EscalationLevel.NONE:
        return "No additional discussion is suggested for this decision."

    lines = [
        "Discussion Recommended",
        "",
        "This decision involves high risk and elevated uncertainty.",
        "The system recommends a brief discussion to align on assumptions and tradeoffs.",
        "",
        "Key factors contributing to uncertainty:",
    ]

    for r in escalation.reasons:
        lines.append(f"- {r}")

    lines.append("")
    lines.append("Suggested questions to guide the discussion:")

    for q in escalation.questions:
        lines.append(f"- {q}")

    lines.append("")
    lines.append(
        "Note: This recommendation does not block the decision. "
        "Its purpose is to ensure shared understanding, not to enforce an outcome."
    )

    return "\n".join(lines)
