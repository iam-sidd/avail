from dataclasses import dataclass
from avail.domain.match import Match


@dataclass(frozen=True)
class LoadEpisode:
    player_id: str
    match: Match
    load_type: str        # Bowling / Batting / Fielding / Travel
    character: str        # Sustained / Explosive / Mixed
    magnitude: str        # Low / Medium / High
    notes: str = ""

