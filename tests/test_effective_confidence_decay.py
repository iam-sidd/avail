from avail.domain.confidence.enums import ConfidenceBand
from avail.domain.confidence.evidence import EvidenceQuality
from avail.domain.confidence.evidence_state import BaselineConfidenceEvidence
from avail.confidence.confidence_state_factory import build_confidence_state_from_baseline
from avail.confidence.effective_confidence_resolver import (
    resolve_effective_confidence_from_decay,
)


def test_no_decay_preserves_baseline_confidence():
    state = build_confidence_state_from_baseline(
        player_id="P1",
        decision_context_id="D1",
        evidence=BaselineConfidenceEvidence(
            data_completeness=EvidenceQuality.GOOD,
            data_consistency=EvidenceQuality.GOOD,
            data_recency=EvidenceQuality.GOOD,
            context_stability=EvidenceQuality.GOOD,
        ),
        decay_state=None,
    )

    effective = resolve_effective_confidence_from_decay(state)

    assert effective.band == ConfidenceBand.HIGH

from datetime import datetime, timedelta
from avail.domain.confidence.decay import DecayProfile
from avail.confidence.decay_evaluator import evaluate_confidence_decay


def test_aging_decay_downgrades_high_to_medium():
    now = datetime.utcnow()

    decay = evaluate_confidence_decay(
        profile=DecayProfile.NORMAL,
        last_reaffirmed_at=now - timedelta(days=10),
        as_of=now,
    )

    state = build_confidence_state_from_baseline(
        player_id="P1",
        decision_context_id="D1",
        evidence=BaselineConfidenceEvidence(
            data_completeness=EvidenceQuality.GOOD,
            data_consistency=EvidenceQuality.GOOD,
            data_recency=EvidenceQuality.GOOD,
            context_stability=EvidenceQuality.GOOD,
        ),
        decay_state=decay,
    )

    effective = resolve_effective_confidence_from_decay(state)

    assert effective.band == ConfidenceBand.MEDIUM

def test_stale_decay_downgrades_medium_to_low():
    now = datetime.utcnow()

    decay = evaluate_confidence_decay(
        profile=DecayProfile.NORMAL,
        last_reaffirmed_at=now - timedelta(days=30),
        as_of=now,
    )

    state = build_confidence_state_from_baseline(
        player_id="P1",
        decision_context_id="D1",
        evidence=BaselineConfidenceEvidence(
            data_completeness=EvidenceQuality.DEGRADED,
            data_consistency=EvidenceQuality.GOOD,
            data_recency=EvidenceQuality.GOOD,
            context_stability=EvidenceQuality.GOOD,
        ),
        decay_state=decay,
    )

    effective = resolve_effective_confidence_from_decay(state)

    assert effective.band == ConfidenceBand.LOW

def test_low_confidence_never_drops_further_due_to_decay():
    now = datetime.utcnow()

    decay = evaluate_confidence_decay(
        profile=DecayProfile.NORMAL,
        last_reaffirmed_at=now - timedelta(days=60),
        as_of=now,
    )

    state = build_confidence_state_from_baseline(
        player_id="P1",
        decision_context_id="D1",
        evidence=BaselineConfidenceEvidence(
            data_completeness=EvidenceQuality.POOR,
            data_consistency=EvidenceQuality.GOOD,
            data_recency=EvidenceQuality.GOOD,
            context_stability=EvidenceQuality.GOOD,
        ),
        decay_state=decay,
    )

    effective = resolve_effective_confidence_from_decay(state)

    assert effective.band == ConfidenceBand.LOW

