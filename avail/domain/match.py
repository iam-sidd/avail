from dataclasses import dataclass
from enum import Enum


class MatchFormat(Enum):
    TEST = "Test"
    ODI = "ODI"
    T20 = "T20"


@dataclass(frozen=True)
class Match:
    match_id: str
    format: MatchFormat
    importance: str

