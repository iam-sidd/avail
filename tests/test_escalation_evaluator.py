from avail.escalation.escalation_evaluator import evaluate_escalation
from avail.domain.confidence.enums import ConfidenceBand
from avail.domain.risk.enums import RiskBand
from avail.domain.escalation.escalation import EscalationLevel


def test_escalation_triggers_on_low_confidence_and_high_risk():
    escalation = evaluate_escalation(
        effective_confidence=ConfidenceBand.LOW,
        risk_band=RiskBand.HIGH,
        confidence_drivers=["Low confidence due to memory signals"],
        risk_drivers=["High acute workload"],
    )

    assert escalation.level == EscalationLevel.DISCUSSION_REQUIRED
    assert len(escalation.reasons) > 0
    assert len(escalation.questions) > 0

def test_no_escalation_when_confidence_is_high_even_if_risk_is_high():
    escalation = evaluate_escalation(
        effective_confidence=ConfidenceBand.HIGH,
        risk_band=RiskBand.HIGH,
        confidence_drivers=["High confidence from consistent data"],
        risk_drivers=["High match load"],
    )

    assert escalation.level == EscalationLevel.NONE

def test_escalation_reasons_include_confidence_and_risk_drivers():
    confidence_drivers = ["Memory signal: unresolved fatigue"]
    risk_drivers = ["High bowling workload"]

    escalation = evaluate_escalation(
        effective_confidence=ConfidenceBand.LOW,
        risk_band=RiskBand.HIGH,
        confidence_drivers=confidence_drivers,
        risk_drivers=risk_drivers,
    )

    combined = escalation.reasons

    assert any("unresolved fatigue" in r.lower() for r in combined)
    assert any("bowling workload" in r.lower() for r in combined)

def test_no_escalation_when_risk_is_not_high():
    escalation = evaluate_escalation(
        effective_confidence=ConfidenceBand.LOW,
        risk_band=RiskBand.MEDIUM,
        confidence_drivers=["Uncertain training data"],
        risk_drivers=["Moderate cumulative fatigue"],
    )

    assert escalation.level == EscalationLevel.NONE

