from avail.domain.override_record import OverrideRecord


class OverrideService:
    """
    Records human overrides of AVAIL decisions.

    This service:
    - does NOT modify decisions
    - does NOT recompute recommendations
    - only records divergence + accountability
    """

    def __init__(self, repository):
        self.repository = repository

    def record_override(
        self,
        *,
        decision_id: str,
        overridden_by: str,
        reason: str,
        acknowledged_risks: list,
    ) -> str:
        override = OverrideRecord(
            decision_id=decision_id,
            overridden_by=overridden_by,
            reason=reason,
            acknowledged_risks=acknowledged_risks,
        )

        return self.repository.save_override(override)
