import uuid
import psycopg2
import psycopg2.extras

from avail.domain.decision_context import DecisionContext
from avail.domain.override_record import OverrideRecord


class PostgresDecisionRepository:
    """
    PostgreSQL-backed repository for AVAIL decisions and overrides.

    This repository is append-only.
    No updates. No deletes.
    """

    def __init__(self, dsn: str):
        self.conn = psycopg2.connect(dsn)

    def save_decision(
        self,
        context: DecisionContext,
        explanation: dict,
    ) -> str:
        decision_id = str(uuid.uuid4())

        with self.conn:
            with self.conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO decisions (
                        decision_id,
                        player_id,
                        match_id,
                        availability,
                        preferred_scenario,
                        rule_version
                    ) VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    (
                        decision_id,
                        context.player_id,
                        context.match_id,
                        context.availability,
                        explanation.get("preferred_scenario"),
                        context.rule_version,
                    ),
                )

                cur.execute(
                    """
                    INSERT INTO decision_explanations (
                        explanation_id,
                        decision_id,
                        summary,
                        current_load,
                        constraints,
                        forward_impact,
                        risks,
                        rationale
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        str(uuid.uuid4()),
                        decision_id,
                        explanation["summary"],
                        psycopg2.extras.Json(explanation["current_load"]),
                        psycopg2.extras.Json(explanation["constraints"]),
                        psycopg2.extras.Json(explanation["forward_impact"]),
                        psycopg2.extras.Json(explanation.get("risks", [])),
                        context.rationale,
                    ),
                )

        return decision_id

    def save_override(self, override: OverrideRecord) -> str:
        override_id = str(uuid.uuid4())

        with self.conn:
            with self.conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO decision_overrides (
                        override_id,
                        decision_id,
                        overridden_by,
                        reason,
                        acknowledged_risks
                    ) VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        override_id,
                        override.decision_id,
                        override.overridden_by,
                        override.reason,
                        psycopg2.extras.Json(override.acknowledged_risks),
                    ),
                )

        return override_id

    # ------------------------------------------------------------------
    # NEW READ METHODS
    # ------------------------------------------------------------------

    def list_decisions(self, limit: int = 20):
        try:
            with self.conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                cur.execute(
                    """
                    SELECT decision_id, player_id, match_id, availability, rule_version, created_at
                    FROM decisions
                    ORDER BY created_at DESC
                    LIMIT %s
                    """,
                    (limit,),
                )
                return cur.fetchall()
        except Exception:
            self.conn.rollback()
            raise

    def get_decision(self, decision_id: str):
        try:
            with self.conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                cur.execute(
                    """
                    SELECT *
                    FROM decisions
                    WHERE decision_id = %s
                    """,
                    (decision_id,),
                )
                decision = cur.fetchone()

                if decision is None:
                    return None

                cur.execute(
                    """
                    SELECT summary, current_load, constraints, forward_impact, risks, rationale
                    FROM decision_explanations
                    WHERE decision_id = %s
                    """,
                    (decision_id,),
                )
                explanation = cur.fetchone()

                return {
                    "decision": decision,
                    "explanation": explanation,
                }
        except Exception:
            self.conn.rollback()
            raise

    def get_overrides(self, decision_id: str):
        try:
            with self.conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                cur.execute(
                    """
                    SELECT override_id, overridden_by, reason, acknowledged_risks, created_at
                    FROM decision_overrides
                    WHERE decision_id = %s
                    ORDER BY created_at ASC
                    """,
                    (decision_id,),
                )
                return cur.fetchall()
        except Exception:
            self.conn.rollback()
            raise
            
