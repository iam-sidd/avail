def generate_scenarios(blocked_scenarios):
    """
    Returns a list of feasible scenarios given blocked ones.
    """

    all_scenarios = [
        "Full role",
        "Limited role",
        "Rest",
    ]

    return [
        scenario
        for scenario in all_scenarios
        if scenario not in blocked_scenarios
    ]

