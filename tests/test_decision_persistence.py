from avail.application.decision_service import DecisionService
from avail.persistence.in_memory import InMemoryDecisionRepository
from avail.domain.load_episode import LoadEpisode
from avail.domain.match import Match, MatchFormat
from avail.domain.recovery_window import RecoveryWindow
from avail.domain.subjective_state import SubjectiveState


def test_decision_is_persisted_with_explanation():
    repo = InMemoryDecisionRepository()
    service = DecisionService(repo)

    m1 = Match("M1", MatchFormat.TEST, "Series")
    m2 = Match("M2", MatchFormat.T20, "League")

    episodes = [
        LoadEpisode("P1", m1, "Bowling", "Sustained", "High"),
        LoadEpisode("P1", m2, "Bowling", "Explosive", "High"),
    ]

    recovery = [RecoveryWindow(1, "Poor", ["Travel"])]
    subjective = SubjectiveState(3, 4, 2, False)

    result = service.make_decision(
        player_id="P1",
        match_id="M3",
        load_episodes=episodes,
        recovery_windows=recovery,
        subjective_state=subjective,
    )

    assert result["decision_id"] is not None
    assert "summary" in result["explanation"]

