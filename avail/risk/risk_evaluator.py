from collections import Counter
from typing import Dict

from avail.load_model.dimensions import LoadDimension, LoadState
from avail.domain.risk.enums import RiskBand


def evaluate_risk(
    *,
    load_states: Dict[LoadDimension, LoadState],
) -> RiskBand:
    """
    Derives coarse-grained risk from current load states.

    v0.2 rules:
    - Any HIGH load → HIGH risk
    - Two or more MEDIUM loads → MEDIUM risk
    - Else → LOW risk
    """

    counts = Counter(load_states.values())

    if counts[LoadState.HIGH] >= 1:
        return RiskBand.HIGH

    if counts[LoadState.MEDIUM] >= 2:
        return RiskBand.MEDIUM

    return RiskBand.LOW

