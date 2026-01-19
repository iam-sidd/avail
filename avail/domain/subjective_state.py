from dataclasses import dataclass


@dataclass(frozen=True)
class SubjectiveState:
    soreness: int         # 1–5
    fatigue: int          # 1–5
    mental_load: int      # 1–5
    medical_flag: bool
