from datetime import datetime, timedelta

from avail.domain.confidence.decay import DecayProfile, DecayStatus
from avail.confidence.decay_evaluator import evaluate_confidence_decay


def test_normal_profile_fresh_confidence():
    now = datetime.utcnow()

    state = evaluate_confidence_decay(
        profile=DecayProfile.NORMAL,
        last_reaffirmed_at=now - timedelta(days=2),
        as_of=now,
    )

    assert state.status == DecayStatus.FRESH
    assert any("fresh" in d.lower() for d in state.drivers)

def test_normal_profile_aging_confidence():
    now = datetime.utcnow()

    state = evaluate_confidence_decay(
        profile=DecayProfile.NORMAL,
        last_reaffirmed_at=now - timedelta(days=10),
        as_of=now,
    )

    assert state.status == DecayStatus.AGING
    assert any("aging" in d.lower() for d in state.drivers)

def test_normal_profile_stale_confidence():
    now = datetime.utcnow()

    state = evaluate_confidence_decay(
        profile=DecayProfile.NORMAL,
        last_reaffirmed_at=now - timedelta(days=30),
        as_of=now,
    )

    assert state.status == DecayStatus.STALE
    assert any("stale" in d.lower() for d in state.drivers)

def test_fast_profile_decays_faster_than_slow():
    now = datetime.utcnow()
    reference_time = now - timedelta(days=6)

    fast_state = evaluate_confidence_decay(
        profile=DecayProfile.FAST,
        last_reaffirmed_at=reference_time,
        as_of=now,
    )

    slow_state = evaluate_confidence_decay(
        profile=DecayProfile.SLOW,
        last_reaffirmed_at=reference_time,
        as_of=now,
    )

    assert fast_state.status != slow_state.status


import pytest


def test_as_of_before_last_reaffirmed_raises():
    now = datetime.utcnow()

    with pytest.raises(ValueError):
        evaluate_confidence_decay(
            profile=DecayProfile.NORMAL,
            last_reaffirmed_at=now,
            as_of=now - timedelta(days=1),
        )

