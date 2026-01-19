from avail.decision_logic.decision_engine import evaluate_decision
from avail.domain.load_episode import LoadEpisode
from avail.domain.match import Match, MatchFormat
from avail.domain.recovery_window import RecoveryWindow
from avail.domain.subjective_state import SubjectiveState


def test_all_rounder_mixed_load_leads_to_constraints():
    m1 = Match("M1", MatchFormat.TEST, "Series")
    m2 = Match("M2", MatchFormat.T20, "League")

    episodes = [
        # Bowling load
        LoadEpisode("P2", m1, "Bowling", "Sustained", "High"),
        # Batting load
        LoadEpisode("P2", m1, "Batting", "Sustained", "High"),
        # Explosive T20 batting
        LoadEpisode("P2", m2, "Batting", "Explosive", "High"),
    ]

    recovery = [
        RecoveryWindow(2, "Moderate", ["Training"])
    ]

    subjective = SubjectiveState(
        soreness=2,
        fatigue=4,
        mental_load=3,
        medical_flag=False,
    )

    context, load_eval = evaluate_decision(
        player_id="P2",
        match_id="M3",
        load_episodes=episodes,
        recovery_windows=recovery,
        subjective_state=subjective,
    )

    # We expect constraints, not full availability
    assert context.availability == "Available with constraints"
    assert "Limited role" in context.allowed_scenarios

    # Cumulative fatigue should be elevated
    assert any(
        "batting" in d.lower()
        for d in load_eval.drivers.get(
            list(load_eval.drivers.keys())[1], []
        )
    )

