from enum import Enum


class RiskBand(str, Enum):
    """
    Coarse-grained risk classification.

    Risk represents downside magnitude if the decision goes wrong.
    It is NOT probability and NOT confidence.
    """

    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

