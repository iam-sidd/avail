from enum import Enum


class DecayProfile(str, Enum):
    """
    Describes how confidence weakens over time.
    """

    FAST = "fast"      # e.g. volatile data, fragile assumptions
    NORMAL = "normal"  # default
    SLOW = "slow"      # strong human judgment, stable context


class DecayStatus(str, Enum):
    """
    Qualitative description of decay impact.
    """

    FRESH = "fresh"
    AGING = "aging"
    STALE = "stale"

