from dataclasses import dataclass

from .evidence import EvidenceQuality


@dataclass(frozen=True)
class BaselineConfidenceEvidence:
    """
    Qualitative assessment of evidence quality used to compute
    baseline system confidence.

    This class contains NO logic.
    """

    data_completeness: EvidenceQuality
    data_consistency: EvidenceQuality
    data_recency: EvidenceQuality
    context_stability: EvidenceQuality

