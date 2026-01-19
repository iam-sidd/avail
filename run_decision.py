from avail.decision_logic.decision_engine import evaluate_decision
from avail.explainers.decision_explainer import explain_decision


from avail.domain.match import Match, MatchFormat
from avail.domain.load_episode import LoadEpisode
from avail.domain.recovery_window import RecoveryWindow
from avail.domain.subjective_state import SubjectiveState


def run_case():
    # -------------------------
    # INPUTS (what staff provides)
    # -------------------------

    m1 = Match("M1", MatchFormat.TEST, "Border-Gavaskar")
    m2 = Match("M2", MatchFormat.T20, "IPL")

    load_episodes = [
        LoadEpisode("P1", m1, "Bowling", "Sustained", "High"),
        LoadEpisode("P1", m2, "Bowling", "Explosive", "High"),
    ]

    recovery_windows = [
        RecoveryWindow(days=1, quality="Poor", disruptions=["Travel"])
    ]

    subjective_state = SubjectiveState(
        soreness=3,
        fatigue=4,
        mental_load=2,
        medical_flag=False,
    )

    # -------------------------
    # RUN DECISION
    # -------------------------

    context, load_eval = evaluate_decision(
        player_id="P1",
        match_id="M3",
        load_episodes=load_episodes,
        recovery_windows=recovery_windows,
        subjective_state=subjective_state,
    )

    explanation = explain_decision(
    context=context,
    load_eval=load_eval,
    )

    # -------------------------
    # OUTPUTS
    # -------------------------

    print("\n==============================")
    print("AVAIL — PLAYER AVAILABILITY")
    print("==============================\n")

    print(f"Availability: {context.availability}\n")

    print("Recommended Scenarios:")
    for s in context.allowed_scenarios:
        print(f"  - {s}")

    print("\nBlocked Scenarios:")
    for s in context.blocked_scenarios:
        print(f"  - {s}")

    print("\nConstraints:")
    for c in context.constraints:
        print(f"  - {c}")

    print("\n--- Coach Brief ---")
    print(explanation["summary"])

    print("\n--- Analyst Notes ---")
    for d in explanation.get("details", []):
        print(f"  - {d}")


if __name__ == "__main__":
    run_case()

