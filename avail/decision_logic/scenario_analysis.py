from avail.decision_logic.simulation import simulate_scenario
from avail.load_model.dimensions import LoadDimension, LoadState


def analyze_scenarios(
    *,
    allowed_scenarios,
    current_load_states,
):
    """
    For each scenario, project next-state risks.
    """

    analysis = {}

    for scenario in allowed_scenarios:
        projected = simulate_scenario(
            scenario=scenario,
            current_load_states=current_load_states,
        )

        risk_flags = []

        if projected[LoadDimension.CUMULATIVE] == LoadState.HIGH:
            risk_flags.append("Cumulative fatigue persists")

        if projected[LoadDimension.RECOVERY_DEBT] == LoadState.HIGH:
            risk_flags.append("Recovery debt remains")

        if projected[LoadDimension.ACUTE] == LoadState.HIGH:
            risk_flags.append("Acute load pressure continues")

        analysis[scenario] = {
            "projected_load_states": projected,
            "future_risks": risk_flags,
        }

    return analysis

