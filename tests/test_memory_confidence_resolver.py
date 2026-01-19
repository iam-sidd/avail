from avail.domain.confidence.enums import ConfidenceBand
from avail.domain.confidence.effective_confidence import EffectiveConfidence
from avail.confidence.memory_confidence_resolver import apply_memory_signals


def test_no_memory_signals_preserves_confidence():
    base = EffectiveConfidence(
        band=ConfidenceBand.HIGH,
        drivers=["Effective confidence before memory"],
    )

    result = apply_memory_signals(
        effective_confidence=base,
        memory_signals=[],
    )

    assert result.band == ConfidenceBand.HIGH
    assert result.drivers == base.drivers

from datetime import datetime
from avail.domain.confidence.memory_signal import MemorySignal
from avail.domain.confidence.enums import MemorySignalType


def test_single_memory_signal_caps_high_to_medium():
    base = EffectiveConfidence(
        band=ConfidenceBand.HIGH,
        drivers=["Effective confidence before memory"],
    )

    memory = MemorySignal(
        signal_type=MemorySignalType.OVERRIDE_PATTERN,
        first_observed_at=datetime.utcnow(),
        last_observed_at=datetime.utcnow(),
        signal_strength="moderate",
        drivers=["Repeated overrides in recent matches"],
    )

    result = apply_memory_signals(
        effective_confidence=base,
        memory_signals=[memory],
    )

    assert result.band == ConfidenceBand.MEDIUM
    assert any("memory signal" in d.lower() for d in result.drivers)

def test_single_memory_signal_does_not_force_low():
    base = EffectiveConfidence(
        band=ConfidenceBand.MEDIUM,
        drivers=["Effective confidence before memory"],
    )

    memory = MemorySignal(
        signal_type=MemorySignalType.UNRESOLVED_FATIGUE,
        first_observed_at=datetime.utcnow(),
        last_observed_at=datetime.utcnow(),
        signal_strength="weak",
        drivers=["Fatigue signals unresolved"],
    )

    result = apply_memory_signals(
        effective_confidence=base,
        memory_signals=[memory],
    )

    assert result.band == ConfidenceBand.MEDIUM

def test_multiple_memory_signals_force_low_confidence():
    base = EffectiveConfidence(
        band=ConfidenceBand.HIGH,
        drivers=["Effective confidence before memory"],
    )

    memory_1 = MemorySignal(
        signal_type=MemorySignalType.OVERRIDE_PATTERN,
        first_observed_at=datetime.utcnow(),
        last_observed_at=datetime.utcnow(),
        signal_strength="strong",
        drivers=["Repeated overrides observed"],
    )

    memory_2 = MemorySignal(
    signal_type=MemorySignalType.ESCALATION_WITHOUT_RESOLUTION,
    first_observed_at=datetime.utcnow(),
    last_observed_at=datetime.utcnow(),
    signal_strength="moderate",
    drivers=["Past confidence proved misleading"],
   )


    result = apply_memory_signals(
        effective_confidence=base,
        memory_signals=[memory_1, memory_2],
    )

    assert result.band == ConfidenceBand.LOW

