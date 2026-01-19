from enum import Enum


class ConfidenceBand(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class ConfidenceDeltaDirection(str, Enum):
    INCREASE = "increase"
    DECREASE = "decrease"


class MemorySignalType(str, Enum):
    REPEATED_LOAD_STRESS = "repeated_load_stress"
    CHRONIC_VOLATILITY = "chronic_volatility"
    UNRESOLVED_FATIGUE = "unresolved_fatigue"
    ESCALATION_WITHOUT_RESOLUTION = "escalation_without_resolution"
    OVERRIDE_PATTERN = "override_pattern"

