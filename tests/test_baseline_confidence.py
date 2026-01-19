from avail.domain.confidence.evidence import EvidenceQuality
from avail.domain.confidence.evidence_state import BaselineConfidenceEvidence
from avail.confidence.baseline_evaluator import evaluate_baseline_confidence
from avail.domain.confidence.enums import ConfidenceBand


def test_all_good_evidence_results_in_high_confidence():
    evidence = BaselineConfidenceEvidence(
        data_completeness=EvidenceQuality.GOOD,
        data_consistency=EvidenceQuality.GOOD,
        data_recency=EvidenceQuality.GOOD,
        context_stability=EvidenceQuality.GOOD,
    )

    band, drivers = evaluate_baseline_confidence(evidence)

    assert band == ConfidenceBand.HIGH
    assert len(drivers) == 1

def test_any_poor_evidence_results_in_low_confidence():
    evidence = BaselineConfidenceEvidence(
        data_completeness=EvidenceQuality.POOR,
        data_consistency=EvidenceQuality.GOOD,
        data_recency=EvidenceQuality.GOOD,
        context_stability=EvidenceQuality.GOOD,
    )

    band, drivers = evaluate_baseline_confidence(evidence)

    assert band == ConfidenceBand.LOW
    assert any("poor" in d.lower() for d in drivers)

def test_mixed_evidence_results_in_medium_confidence():
    evidence = BaselineConfidenceEvidence(
        data_completeness=EvidenceQuality.GOOD,
        data_consistency=EvidenceQuality.DEGRADED,
        data_recency=EvidenceQuality.GOOD,
        context_stability=EvidenceQuality.GOOD,
    )

    band, drivers = evaluate_baseline_confidence(evidence)

    assert band == ConfidenceBand.MEDIUM
    assert any("degraded" in d.lower() for d in drivers)
from avail.confidence.confidence_state_factory import (
    build_confidence_state_from_baseline,
)


def test_confidence_state_factory_uses_baseline_evaluator():
    evidence = BaselineConfidenceEvidence(
        data_completeness=EvidenceQuality.GOOD,
        data_consistency=EvidenceQuality.DEGRADED,
        data_recency=EvidenceQuality.GOOD,
        context_stability=EvidenceQuality.GOOD,
    )

    state = build_confidence_state_from_baseline(
        player_id="P1",
        decision_context_id="D1",
        evidence=evidence,
    )

    assert state.baseline_band == ConfidenceBand.MEDIUM
    assert state.baseline_drivers
    assert state.confidence_events == []
    assert state.memory_signals == []

