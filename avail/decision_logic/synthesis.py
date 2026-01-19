from avail.load_model.dimensions import LoadDimension, LoadState


def synthesize_recommendation(
    *,
    load_states,
    allowed_scenarios,
    scenario_analysis,
):
    """
    Uses future risk containment to choose preferred scenario.
    """

    risks = []

    if load_states[LoadDimension.CUMULATIVE] == LoadState.HIGH:
        risks.append("High cumulative fatigue")

    if load_states[LoadDimension.RECOVERY_DEBT] == LoadState.HIGH:
        risks.append("Unresolved recovery debt")

    if load_states[LoadDimension.ACUTE] == LoadState.HIGH:
        risks.append("Acute load escalation risk")

    # Conservative preference order
    preference_order = ["Limited role", "Full role", "Rest"]

    preferred = None
    for option in preference_order:
        if option in allowed_scenarios:
            preferred = option
            break

    # Availability logic
    if preferred is None:
        availability = "Not recommended"
    elif preferred == "Rest":
        availability = "Not recommended"
    elif preferred == "Limited role":
        availability = "Available with constraints"
    else:
        availability = "Available"

    return {
        "availability": availability,
        "preferred_scenario": preferred,
        "risks": risks,
        "scenario_analysis": scenario_analysis,
    }
