from dataclasses import dataclass
from typing import List, Optional, Dict, Any


@dataclass
class DecisionContext:
    player_id: str
    match_id: str
    
    availability: Optional[str] = None
    allowed_scenarios: List[str] = None
    blocked_scenarios: List[str] = None
    constraints: List[str] = None
    risks: List[str] = None
    
    scenario_analysis: Optional[Dict[str, Any]] = None
    
    rationale: Optional[str] = None
    rule_version: Optional[str] = None

