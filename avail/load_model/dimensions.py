from enum import Enum


class LoadDimension(Enum):
    ACUTE = "acute_load"
    CUMULATIVE = "cumulative_fatigue"
    RECOVERY_DEBT = "recovery_debt"
    VOLATILITY = "volatility"


class LoadState(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

