
from avail.decision_logic.decision_engine import evaluate_decision
from avail.explainers.decision_explainer import explain_decision
from avail.domain.load_episode import LoadEpisode
from avail.domain.match import Match, MatchFormat
from avail.domain.recovery_window import RecoveryWindow
from avail.domain.subjective_state import SubjectiveState


def test_explanation_mentions_recovery_and_limited_role():
    m1 = Match("M1", MatchFormat.TEST, "Series")
    m2 = Match("M2", MatchFormat.T20, "League")

    episodes = [
        LoadEpisode("P1", m1, "Bowling", "Sustained", "High"),
        LoadEpisode("P1", m2, "Bowling", "Explosive", "High"),
    ]

    recovery = [RecoveryWindow(1, "Poor", ["Travel"])]

    subjective = SubjectiveState(3, 4, 2, False)

    context, load_eval = evaluate_decision(
        player_id="P1",
        match_id="M3",
        load_episodes=episodes,
        recovery_windows=recovery,
        subjective_state=subjective,
    )

    explanation = explain_decision(context=context, load_eval=load_eval)

    joined = " ".join(
        explanation["current_load"] + explanation["forward_impact"]
    ).lower()

    assert "recovery" in joined
    assert "limited" in explanation["summary"].lower()
