from typing import Dict

from avail.load_model.dimensions import LoadDimension, LoadState


def simulate_scenario(
    *,
    scenario: str,
    current_load_states: Dict[LoadDimension, LoadState],
):
    """
    Returns projected load states AFTER applying the scenario.
    This is a directional, rule-based projection.
    """

    projected = dict(current_load_states)

    if scenario == "Full role":
        # Escalates acute and recovery pressure
        projected[LoadDimension.ACUTE] = LoadState.HIGH
        projected[LoadDimension.RECOVERY_DEBT] = LoadState.HIGH

    elif scenario == "Limited role":
        # Contains acute escalation but doesn't fix cumulative
        if projected[LoadDimension.ACUTE] == LoadState.HIGH:
            projected[LoadDimension.ACUTE] = LoadState.MEDIUM

    elif scenario == "Rest":
        # Clears acute and recovery pressure
        projected[LoadDimension.ACUTE] = LoadState.LOW
        projected[LoadDimension.RECOVERY_DEBT] = LoadState.LOW

    return projected

