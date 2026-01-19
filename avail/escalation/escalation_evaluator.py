from avail.domain.escalation.escalation import EscalationLevel
from avail.domain.escalation.escalation_context import EscalationContext
from avail.domain.confidence.enums import ConfidenceBand
from avail.domain.risk.enums import RiskBand


def evaluate_escalation(
    *,
    effective_confidence: ConfidenceBand,
    risk_band: RiskBand,
    confidence_drivers: list[str],
    risk_drivers: list[str],
) -> EscalationContext:
    """
    Determines whether a decision requires mandatory human discussion.
    """

    if (
        effective_confidence == ConfidenceBand.LOW
        and risk_band == RiskBand.HIGH
    ):
        reasons = [
            "High-risk decision with limited confidence",
            *confidence_drivers,
            *risk_drivers,
        ]

        questions = [
            "What assumptions are we making that could be wrong?",
            "What evidence would change this decision?",
            "What is the cost of being wrong today vs later?",
            "Who is accountable for this call?",
        ]

        return EscalationContext(
            level=EscalationLevel.DISCUSSION_REQUIRED,
            reasons=reasons,
            questions=questions,
        )

    return EscalationContext(
        level=EscalationLevel.NONE,
        reasons=[],
        questions=[],
    )

