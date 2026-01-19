# AVAIL v0.1 — Decision‑Centric Player Availability System

## 1. What AVAIL Is

AVAIL is a **decision‑support system** for managing player availability and workload under uncertainty.

It is explicitly **not** a prediction engine, selection optimizer, or medical system.

AVAIL formalizes how professional teams *reason* about:

* availability vs rest
* short‑term needs vs medium‑term risk
* uncertainty, fatigue, and recovery constraints

The system is **deterministic, explainable, and human‑in‑the‑loop by design**.

---

## 2. Core Design Principles (Non‑Negotiable)

1. **Decision Support, Not Automation**

   * AVAIL never enforces actions
   * Humans can override every recommendation

2. **No Black Boxes**

   * No ML models
   * No hidden scores
   * Every decision is explainable

3. **Explicit Assumptions**

   * Subjective inputs are declared
   * Trade‑offs are visible

4. **Append‑Only Truth**

   * Decisions are immutable
   * Overrides annotate history, never rewrite it

5. **Versioned Semantics**

   * Rule meaning is frozen per version
   * v0.1 decisions are never reinterpreted

---

## 3. System Scope (v0.1)

### In Scope

* Load evaluation (acute, cumulative, recovery, volatility)
* Multi‑format interaction (Test → T20)
* Forward scenario comparison (without prediction)
* Constrained availability recommendations
* Human‑readable explanations
* Override accountability
* Read‑only audit API

### Explicitly Out of Scope

* Injury prediction
* Performance forecasting
* Squad selection
* Optimization or ranking
* Medical clearance
* Dashboards or UI

---

## 4. High‑Level Architecture

```
Domain Layer
  ├─ Player, Match, LoadEpisode, SubjectiveState
  ├─ DecisionContext, OverrideRecord

Decision Logic
  ├─ Load evaluation
  ├─ Constraints
  ├─ Scenario generation
  ├─ Forward simulation
  ├─ Recommendation synthesis

Application Layer
  ├─ DecisionService
  ├─ OverrideService

Persistence Layer (PostgreSQL)
  ├─ decisions (append‑only)
  ├─ decision_explanations
  ├─ decision_overrides

Presentation
  ├─ Structured JSON presenter
  ├─ Narrative / coach brief presenter

API (Read‑Only)
  ├─ /decisions
  ├─ /decisions/{id}
  ├─ /decisions/{id}/overrides
  ├─ /decisions/{id}/narrative
```

Each layer depends **only inward**, never outward.

---

## 5. Domain Model Overview

### LoadEpisode

Represents a single workload event.

Key attributes:

* load_type: Bowling | Batting
* character: Sustained | Explosive
* magnitude: Low | Medium | High

AVAIL reasons about **load**, not player labels.

---

### SubjectiveState

Declared human inputs:

* soreness (1–5)
* fatigue (1–5)
* mental_load (1–5)
* medical_flag (boolean)

Subjective inputs are treated as **first‑class signals**, not noise.

---

### DecisionContext

The immutable output of the decision engine.

Contains:

* availability
* allowed scenarios
* blocked scenarios
* constraints applied
* risks
* rationale
* rule version

---

## 6. Load Model (v0.1)

AVAIL evaluates four dimensions:

1. **Acute Load**

   * Triggered by recent explosive, high‑magnitude episodes

2. **Cumulative Fatigue**

   * Sustained high‑load episodes
   * Includes sustained batting load (all‑rounders)
   * Modified by subjective fatigue

3. **Recovery Debt**

   * Compressed or poor‑quality recovery windows

4. **Volatility**

   * Multi‑format transitions in short timeframes

Each dimension produces:

* a state (Low / Medium / High)
* explicit drivers (human‑readable)

No dimension is collapsed into a single score.

---

## 7. Decision Logic Flow

1. Evaluate current load state
2. Apply hard constraints (safety gates)
3. Generate feasible scenarios
4. Simulate forward impact of scenarios
5. Synthesize recommendation
6. Produce DecisionContext

AVAIL prefers:

> **Constrained availability over rest when risk can be contained**

Rest is treated as *non‑availability*, not as a default safety move.

---

## 8. Forward Scenario Simulation

AVAIL does **not predict outcomes**.

Instead, it compares:

* risk escalation
* recovery debt propagation
* volatility amplification

across hypothetical choices:

* Full role
* Limited role
* Rest

This enables explicit trade‑off discussion.

---

## 9. Explanation Layer

Two parallel representations exist:

### 9.1 Structured Explanation (JSON)

Used for:

* APIs
* tooling
* analysts

Grouped into:

* summary
* current load
* constraints
* forward outlook
* risks

### 9.2 Narrative / Coach Brief

Plain‑text, human‑readable memo.

Used for:

* coaches
* management
* quick review

This view is **derived**, never stored separately.

---

## 10. Persistence Model

### PostgreSQL Tables

1. **decisions**

   * immutable decision record

2. **decision_explanations**

   * explanation snapshot at decision time

3. **decision_overrides**

   * human divergence with accountability

All tables are **append‑only**.

No updates. No deletes.

---

## 11. Overrides (Critical Concept)

Overrides are:

* not failures
* not corrections
* not violations

They are **facts about decision‑making under pressure**.

Each override records:

* who overrode
* why
* which risks were acknowledged

AVAIL never mutates the original decision.

---

## 12. Read‑Only API

The API is intentionally limited.

### Endpoints

* `GET /decisions`
* `GET /decisions/{id}`
* `GET /decisions/{id}/overrides`
* `GET /decisions/{id}/narrative`

No write endpoints exist.

This preserves trust and auditability.

---

## 13. What v0.1 Guarantees

* Deterministic decisions
* Explainable reasoning
* Human override support
* Audit‑ready persistence
* No semantic drift

---

## 14. What v0.1 Does NOT Attempt

* Predict injuries
* Optimize selections
* Replace coaches
* Automate decisions

---

## 15. Versioning Discipline

* v0.1 semantics are frozen
* Any behavioral change requires v0.2
* Old decisions are never re‑evaluated

---

## 16. Intended Evolution (Future, Not Implemented)

Potential v0.2 directions:

* New rule versions
* Override pattern analytics
* Auth & access control
* UI layer
* Cross‑sport generalization

These are **explicitly out of scope for v0.1**.

---

## 17. Final Note

AVAIL v0.1 is designed to be:

* boring
* explicit
* trustworthy

If AVAIL is ever impressive because it is *complex*, it has failed.

If AVAIL is trusted because it is *honest*, it is succeeding.
