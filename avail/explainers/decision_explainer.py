from avail.load_model.dimensions import LoadDimension, LoadState


def explain_decision(*, context, load_eval):
    """
    Produces a human-readable explanation of an AVAIL decision.
    Returns a dict of explanation sections.
    """

    explanation = {}

    # -------------------------
    # Summary
    # -------------------------
    explanation["summary"] = (
        f"Availability decision: {context.availability} "
        f"(preferred option: {context.allowed_scenarios[0] if context.allowed_scenarios else 'None'})"
    )

    # -------------------------
    # Load State Explanation
    # -------------------------
    load_lines = []
    for dim, state in load_eval.states.items():
        drivers = load_eval.drivers.get(dim, [])
        if drivers:
            load_lines.append(
                f"{dim.name.replace('_', ' ').title()}: {state.name.lower()} "
                f"due to {', '.join(drivers)}"
            )
        else:
            load_lines.append(
                f"{dim.name.replace('_', ' ').title()}: {state.name.lower()}"
            )

    explanation["current_load"] = load_lines

    # -------------------------
    # Constraints
    # -------------------------
    if context.constraints:
        explanation["constraints"] = context.constraints
    else:
        explanation["constraints"] = ["No explicit constraints applied"]

    # -------------------------
    # Why Not Full Role
    # -------------------------
    if "Full role" in context.blocked_scenarios:
        explanation["why_not_full_role"] = (
            "Full role blocked due to combined acute load pressure "
            "and insufficient recovery opportunity."
        )
    else:
        explanation["why_not_full_role"] = (
            "Full role not preferred due to elevated risk signals."
        )

    # -------------------------
    # Forward-Looking Reasoning
    # -------------------------
    forward = []
    for scenario, analysis in context.scenario_analysis.items():
        risks = analysis["future_risks"]
        if risks:
            forward.append(
                f"If '{scenario}' is chosen: {', '.join(risks)}."
            )
        else:
            forward.append(
                f"If '{scenario}' is chosen: no major future risk escalation detected."
            )

    explanation["forward_impact"] = forward

    return explanation

