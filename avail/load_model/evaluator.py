from dataclasses import dataclass
from typing import Dict, List

from avail.load_model.dimensions import LoadDimension, LoadState
from avail.domain.load_episode import LoadEpisode
from avail.domain.recovery_window import RecoveryWindow
from avail.domain.subjective_state import SubjectiveState


@dataclass(frozen=True)
class LoadEvaluation:
    states: Dict[LoadDimension, LoadState]
    drivers: Dict[LoadDimension, List[str]]


def evaluate_load(
    load_episodes: List[LoadEpisode],
    recovery_windows: List[RecoveryWindow],
    subjective_state: SubjectiveState,
) -> LoadEvaluation:
    """
    Evaluate load states across dimensions.
    """

    states = {}
    drivers = {}

    # -------------------------
    # Acute Load
    # -------------------------
    explosive_events = [
        ep for ep in load_episodes
        if ep.character == "Explosive" and ep.magnitude == "High"
    ]

    if explosive_events:
        states[LoadDimension.ACUTE] = LoadState.HIGH
        drivers[LoadDimension.ACUTE] = ["Recent explosive workload"]
    else:
        states[LoadDimension.ACUTE] = LoadState.MEDIUM
        drivers[LoadDimension.ACUTE] = []

    # -------------------------
    # Cumulative Fatigue
    # -------------------------
    sustained_high = [
        ep for ep in load_episodes
        if ep.character == "Sustained" and ep.magnitude == "High"
    ]

    if len(sustained_high) >= 2:
        states[LoadDimension.CUMULATIVE] = LoadState.HIGH
        drivers[LoadDimension.CUMULATIVE] = [
            "Multiple sustained high-load episodes"
        ]
    else:
        states[LoadDimension.CUMULATIVE] = LoadState.MEDIUM
        drivers[LoadDimension.CUMULATIVE] = []

    # 🔹 ALL-ROUNDER ADDITION — MUST BE INSIDE FUNCTION
    sustained_batting = [
        ep for ep in load_episodes
        if ep.load_type == "Batting"
        and ep.character == "Sustained"
        and ep.magnitude == "High"
    ]

    if sustained_batting:
        drivers[LoadDimension.CUMULATIVE].append(
            "Sustained high-load batting contribution"
        )

    # Subjective modifier
    if subjective_state.fatigue >= 4:
        drivers[LoadDimension.CUMULATIVE].append(
            "Elevated reported fatigue"
        )

    # -------------------------
    # Recovery Debt
    # -------------------------
    compromised_recovery = [
        rw for rw in recovery_windows
        if rw.days <= 2 and rw.quality in ("Poor", "Moderate")
    ]

    if compromised_recovery:
        states[LoadDimension.RECOVERY_DEBT] = LoadState.HIGH
        drivers[LoadDimension.RECOVERY_DEBT] = [
            "Compressed or poor-quality recovery windows"
        ]
    else:
        states[LoadDimension.RECOVERY_DEBT] = LoadState.MEDIUM
        drivers[LoadDimension.RECOVERY_DEBT] = []

    # -------------------------
    # Volatility
    # -------------------------
    formats_seen = {ep.match.format for ep in load_episodes}

    if len(formats_seen) > 1:
        states[LoadDimension.VOLATILITY] = LoadState.HIGH
        drivers[LoadDimension.VOLATILITY] = [
            "Recent multi-format transition"
        ]
    else:
        states[LoadDimension.VOLATILITY] = LoadState.MEDIUM
        drivers[LoadDimension.VOLATILITY] = []

    return LoadEvaluation(states=states, drivers=drivers)
