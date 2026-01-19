from avail.decision_logic.decision_engine import evaluate_decision
from avail.domain.load_episode import LoadEpisode
from avail.domain.match import Match, MatchFormat
from avail.domain.recovery_window import RecoveryWindow
from avail.domain.subjective_state import SubjectiveState


def test_fast_bowler_limited_role_recommended():
    m1 = Match("M1", MatchFormat.TEST, "Series")
    m2 = Match("M2", MatchFormat.T20, "League")

    episodes = [
        LoadEpisode("P1", m1, "Bowling", "Sustained", "High"),
        LoadEpisode("P1", m2, "Bowling", "Explosive", "High"),
    ]

    recovery = [
        RecoveryWindow(1, "Poor", ["Travel"])
    ]

    subjective = SubjectiveState(
        soreness=3,
        fatigue=4,
        mental_load=2,
        medical_flag=False,
    )

    context, load_eval = evaluate_decision(
        player_id="P1",
        match_id="M3",
        load_episodes=episodes,
        recovery_windows=recovery,
        subjective_state=subjective,
    )

    assert context.availability == "Available with constraints"
    assert "Limited role" in context.allowed_scenarios
    assert "Full role" in context.blocked_scenarios
    assert "No consecutive matches" in context.constraints
    assert any("recovery" in r.lower() for r in context.risks)

