from typing import List, Tuple

from avail.domain.confidence.enums import ConfidenceBand
from avail.domain.confidence.evidence import EvidenceQuality
from avail.domain.confidence.evidence_state import BaselineConfidenceEvidence


def evaluate_baseline_confidence(
    evidence: BaselineConfidenceEvidence,
) -> Tuple[ConfidenceBand, List[str]]:
    """
    Computes baseline system confidence from qualitative evidence.

    Rules:
    - Any POOR dimension -> LOW confidence
    - All GOOD dimensions -> HIGH confidence
    - Otherwise -> MEDIUM confidence
    """

    drivers: List[str] = []

    dimensions = {
        "Data completeness": evidence.data_completeness,
        "Data consistency": evidence.data_consistency,
        "Data recency": evidence.data_recency,
        "Context stability": evidence.context_stability,
    }

    # Any severe weakness -> LOW
    if EvidenceQuality.POOR in dimensions.values():
        for name, quality in dimensions.items():
            if quality == EvidenceQuality.POOR:
                drivers.append(f"{name} is poor")
        return ConfidenceBand.LOW, drivers

    # All strong -> HIGH
    if all(quality == EvidenceQuality.GOOD for quality in dimensions.values()):
        drivers.append("All evidence dimensions are strong")
        return ConfidenceBand.HIGH, drivers

    # Otherwise -> MEDIUM
    for name, quality in dimensions.items():
        if quality != EvidenceQuality.GOOD:
            drivers.append(f"{name} is degraded")

    return ConfidenceBand.MEDIUM, drivers

