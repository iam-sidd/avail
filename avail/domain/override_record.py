from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class OverrideRecord:
    decision_id: str
    overridden_by: str          # name / role, not system ID
    reason: str                 # free text, human
    acknowledged_risks: List[str]
