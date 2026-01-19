from avail.decision_logic.constraints import apply_constraints
from avail.decision_logic.scenarios import generate_scenarios
from avail.decision_logic.scenario_analysis import analyze_scenarios
from avail.decision_logic.synthesis import synthesize_recommendation
from avail.load_model.evaluator import evaluate_load
from avail.rules.rule_version import RULE_VERSION
from avail.domain.decision_context import DecisionContext

# NEW imports (composition only)
from avail.risk.risk_evaluator import evaluate_risk
from avail.escalation.escalation_evaluator import evaluate_escalation


def evaluate_decision(
    *,
    player_id: str,
    match_id: str,
    load_episodes,
    recovery_windows,
    subjective_state,
):
    """
    Orchestrates the full AVAIL decision pipeline.

    Steps:
    1. Evaluate current load states
    2. Derive coarse-grained risk
    3. Apply hard constraints
    4. Generate feasible scenarios
    5. Simulate forward impact of scenarios
    6. Synthesize recommendation
    7. Evaluate escalation (risk × confidence)
    8. Produce DecisionContext

    This function contains NO domain rules itself.
    """

    # -------------------------
    # Step 1: Load Evaluation
    # -------------------------
    load_eval = evaluate_load(
        load_episodes=load_episodes,
        recovery_windows=recovery_windows,
        subjective_state=subjective_state,
    )

    # -------------------------
    # Step 1b: Risk Derivation (coarse-grained)
    # -------------------------
    risk_band = evaluate_risk(
        load_states=load_eval.states,
    )

    # -------------------------
    # Step 2: Constraint Gates
    # -------------------------
    constraint_result = apply_constraints(
        load_states=load_eval.states,
        subjective_state=subjective_state,
    )

    blocked_scenarios = constraint_result["blocked_scenarios"]
    constraints = constraint_result["constraints"]

    # -------------------------
    # Step 3: Scenario Generation
    # -------------------------
    allowed_scenarios = generate_scenarios(
        blocked_scenarios=blocked_scenarios
    )

    # -------------------------
    # Step 4: Forward Scenario Simulation
    # -------------------------
    scenario_analysis = analyze_scenarios(
        allowed_scenarios=allowed_scenarios,
        current_load_states=load_eval.states,
    )

    # -------------------------
    # Step 5: Recommendation Synthesis
    # -------------------------
    synthesis = synthesize_recommendation(
        load_states=load_eval.states,
        allowed_scenarios=allowed_scenarios,
        scenario_analysis=scenario_analysis,
    )

    # -------------------------
    # Step 6: Escalation Evaluation
    # -------------------------


    # -------------------------
    # Step 7: Decision Context Assembly
    # -------------------------
    context = DecisionContext(
        player_id=player_id,
        match_id=match_id,
        availability=synthesis["availability"],
        allowed_scenarios=allowed_scenarios,
        blocked_scenarios=blocked_scenarios,
        constraints=constraints,
        risks=synthesis["risks"],
        scenario_analysis=scenario_analysis,
        rationale=(
            "Decision derived from current load states, recovery constraints, "
            "and projected future risk under feasible scenarios. "
            "Forward simulation favors risk containment over short-term load."
        ),
        rule_version=RULE_VERSION,
    )

    return context, load_eval
