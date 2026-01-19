from dataclasses import dataclass


@dataclass(frozen=True)
class Player:
    player_id: str
    name: str
    primary_role: str
    load_sensitivity: str

