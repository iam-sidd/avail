# AVAIL v0.2 — Design & Architecture Documentation

## 1. Purpose of AVAIL

AVAIL is a **decision-centric player availability and load management system**.

It is not a prediction engine, not an optimization engine, and not an automated decision-maker.

Its sole purpose is to **support human decision-making** under uncertainty by:

* Making assumptions explicit
* Separating risk from confidence
* Preserving historical context
* Framing trade-offs clearly

The system is inspired by professional cricket but is designed to generalize to other high-frequency human performance environments.

---

## 2. Core Design Principles (Locked)

1. **Human-in-the-loop always**

   * The system never auto-decides
   * Overrides are first-class events

2. **Separation of Concerns**

   * Load ≠ Risk ≠ Confidence
   * Each is modeled independently

3. **Explicit Uncertainty**

   * The system admits what it does not know
   * Confidence is bounded and traceable

4. **Path Dependence**

   * History matters
   * Forgiveness is slow, accumulation is fast

5. **Explainability over Optimization**

   * Every output must be explainable in natural language

---

## 3. System Scope (v0.2)

### In Scope

* Multi-format load evaluation
* Constraint-based availability reasoning
* Scenario-based forward reasoning
* Explicit confidence modeling
* Temporal memory signals (ingested)
* Risk derivation (internal)
* Escalation logic (internal)
* Narrative explanation
* Decision persistence and override logging

### Out of Scope (by design)

* Injury prediction
* Performance forecasting
* Automated selection
* Learning or model updating

---

## 4. High-Level Architecture

```
Load Episodes + Recovery + Subjective State
        ↓
Load Evaluation (mechanistic)
        ↓
Constraint Gates
        ↓
Scenario Generation
        ↓
Scenario Simulation
        ↓
Recommendation Synthesis
        ↓
Decision Context
        ↓
Narrative Explanation
```

Parallel internal signals:

* Risk derivation (from load states)
* Confidence evaluation (baseline + decay + memory + human input)
* Escalation evaluation (risk × confidence)

---

## 5. Layer 1 — Load & Constraints

### Load Model

* Load is evaluated across multiple dimensions (e.g. acute, cumulative, volatility)
* Each dimension is discretized into qualitative states (LOW / MEDIUM / HIGH)

### Constraints

* Hard safety and governance constraints
* Block infeasible scenarios
* Never softened by confidence

---

## 6. Layer 2 — Uncertainty Representation (Completed)

### Risk

* Represents downside magnitude if the decision goes wrong
* Derived coarsely from load states
* Expressed as `RiskBand` (LOW / MEDIUM / HIGH)

### Confidence

* Represents epistemic certainty
* Constructed from:

  * Baseline data quality
  * Temporal decay
  * Human adjustments (bounded, justified)
  * Memory erosion

### Key Principle

> Risk and confidence are independent and may disagree.

Examples:

* High risk, low confidence
* Moderate risk, high confidence

---

## 7. Layer 3 — Decision Synthesis

* The system generates feasible scenarios
* Simulates forward implications
* Synthesizes a recommendation

Outputs:

* Availability status
* Allowed scenarios
* Blocked scenarios
* Key risks

No probability, no optimization.

---

## 8. Layer 4 — Temporal Memory & Path Dependence (Foundation)

### Memory Signals

* Represent unresolved historical patterns
* Do not encode outcomes
* Only reduce confidence

Examples:

* Repeated overrides
* Chronic volatility
* Unresolved fatigue

### Current State (v0.2)

* Memory signals can be ingested
* Memory affects confidence
* Memory is not yet auto-generated

Learning loops are deferred to v0.3.

---

## 9. Escalation Semantics (Internal)

Escalation logic exists and is tested but not yet exposed.

Principle:

> High risk + low confidence → mandatory human discussion

Escalation never blocks decisions.
It frames governance conversations.

---

## 10. Output & Explanation

### Decision Context

* Availability
* Scenarios
* Constraints
* Risks
* Rationale

### Narrative Explanation

* Written for coaches and decision-makers
* Focused on reasoning, not metrics

---

## 11. Persistence & Overrides

* Decisions are persisted immutably
* Overrides are explicit events
* All human actions are logged with justification

---

## 12. Testing Philosophy

* Tests protect **semantics**, not implementation
* Each layer is tested in isolation
* Integration is conservative

---

## 13. What v0.2 Is — and Is Not

### v0.2 Is

* A serious decision-support system
* Architecturally complete for uncertainty handling
* Governable and auditable

### v0.2 Is Not

* A learning system
* A prediction engine
* A selection optimizer

---

## 14. Forward Path (Not Implemented)

v0.3 candidates:

* Post-hoc outcome logging
* Memory signal generation
* False positive / false negative tracking
* Confidence forgiveness dynamics

---

## 15. Final Note

AVAIL is designed to **earn trust**, not claim it.

It does not pretend to know the future.
It helps humans reason about it.
