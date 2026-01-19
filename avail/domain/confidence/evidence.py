from enum import Enum


class EvidenceQuality(str, Enum):
    GOOD = "good"
    DEGRADED = "degraded"
    POOR = "poor"

