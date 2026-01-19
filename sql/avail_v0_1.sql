-- ===============================
-- AVAIL v0.1 Persistence Schema
-- ===============================

CREATE TABLE decisions (
    decision_id UUID PRIMARY KEY,
    player_id TEXT NOT NULL,
    match_id TEXT NOT NULL,

    availability TEXT NOT NULL,
    preferred_scenario TEXT,

    rule_version TEXT NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- -------------------------------

CREATE TABLE decision_explanations (
    explanation_id UUID PRIMARY KEY,
    decision_id UUID NOT NULL REFERENCES decisions(decision_id),

    summary TEXT NOT NULL,
    current_load JSONB NOT NULL,
    constraints JSONB NOT NULL,
    forward_impact JSONB NOT NULL,
    risks JSONB NOT NULL,
    rationale TEXT NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- -------------------------------

CREATE TABLE decision_overrides (
    override_id UUID PRIMARY KEY,
    decision_id UUID NOT NULL REFERENCES decisions(decision_id),

    overridden_by TEXT NOT NULL,
    reason TEXT NOT NULL,
    acknowledged_risks JSONB NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- -------------------------------
-- Safety guarantees
-- -------------------------------

CREATE INDEX idx_decisions_player_match
ON decisions(player_id, match_id);

CREATE INDEX idx_explanations_decision
ON decision_explanations(decision_id);

CREATE INDEX idx_overrides_decision
ON decision_overrides(decision_id);

