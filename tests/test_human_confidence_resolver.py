from datetime import datetime

from avail.domain.confidence.enums import ConfidenceBand, ConfidenceDeltaDirection
from avail.domain.confidence.effective_confidence import EffectiveConfidence
from avail.domain.confidence.confidence_event import ConfidenceEvent
from avail.confidence.human_confidence_resolver import apply_human_confidence_events


def test_human_increase_medium_to_high():
    base = EffectiveConfidence(
        band=ConfidenceBand.MEDIUM,
        drivers=["Baseline medium confidence"],
    )

    event = ConfidenceEvent(
        confidence_event_id="E1",
        player_id="P1",
        decision_context_id="D1",
        actor_id="analyst_1",
        actor_role="Analyst",
        delta_direction=ConfidenceDeltaDirection.INCREASE,
        delta_magnitude=1,
        justification="Recent training looked controlled",
        assumption_scope=None,
        timestamp=datetime.utcnow(),
    )

    result = apply_human_confidence_events(
        effective_confidence=base,
        events=[event],
    )

    assert result.band == ConfidenceBand.HIGH
    assert any("human judgment" in d.lower() for d in result.drivers)
def test_human_cannot_jump_low_to_high():
    base = EffectiveConfidence(
        band=ConfidenceBand.LOW,
        drivers=["Baseline low confidence"],
    )

    event = ConfidenceEvent(
        confidence_event_id="E2",
        player_id="P1",
        decision_context_id="D1",
        actor_id="coach_1",
        actor_role="Head Coach",
        delta_direction=ConfidenceDeltaDirection.INCREASE,
        delta_magnitude=1,
        justification="Gut feeling",
        assumption_scope=None,
        timestamp=datetime.utcnow(),
    )

    result = apply_human_confidence_events(
        effective_confidence=base,
        events=[event, event],  # even repeated
    )

    assert result.band == ConfidenceBand.MEDIUM
def test_human_decrease_high_to_medium():
    base = EffectiveConfidence(
        band=ConfidenceBand.HIGH,
        drivers=["Baseline high confidence"],
    )

    event = ConfidenceEvent(
        confidence_event_id="E3",
        player_id="P1",
        decision_context_id="D1",
        actor_id="medical_1",
        actor_role="Medical",
        delta_direction=ConfidenceDeltaDirection.DECREASE,
        delta_magnitude=1,
        justification="Minor niggle observed",
        assumption_scope=None,
        timestamp=datetime.utcnow(),
    )

    result = apply_human_confidence_events(
        effective_confidence=base,
        events=[event],
    )

    assert result.band == ConfidenceBand.MEDIUM
def test_confidence_does_not_exceed_high():
    base = EffectiveConfidence(
        band=ConfidenceBand.HIGH,
        drivers=["Already high confidence"],
    )

    event = ConfidenceEvent(
        confidence_event_id="E4",
        player_id="P1",
        decision_context_id="D1",
        actor_id="analyst_2",
        actor_role="Analyst",
        delta_direction=ConfidenceDeltaDirection.INCREASE,
        delta_magnitude=1,
        justification="More optimism",
        assumption_scope=None,
        timestamp=datetime.utcnow(),
    )

    result = apply_human_confidence_events(
        effective_confidence=base,
        events=[event],
    )

    assert result.band == ConfidenceBand.HIGH

