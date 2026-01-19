from typing import List

from avail.load_model.dimensions import LoadDimension, LoadState
from avail.domain.subjective_state import SubjectiveState


def apply_constraints(
    load_states,
    subjective_state: SubjectiveState,
) -> dict:
    """
    Returns a dict with:
    - blocked_scenarios
    - constraints
    """

    blocked = []
    constraints = []

    # -------------------------
    # Hard Safety Gates
    # -------------------------

    if (
        load_states[LoadDimension.ACUTE] == LoadState.HIGH
        and load_states[LoadDimension.RECOVERY_DEBT] == LoadState.HIGH
    ):
        blocked.append("Full role")
        constraints.append("No consecutive matches")

    if subjective_state.fatigue >= 4:
        blocked.append("Death overs / full spell role")

    return {
        "blocked_scenarios": blocked,
        "constraints": constraints,
    }

