# AVAIL v0.2 — Epistemic Design Documentation

## 1. Purpose of v0.2

AVAIL v0.2 extends the v0.1 decision-support system by formalizing **epistemic uncertainty**, **confidence**, and **path dependence** without introducing prediction, automation, or outcome-driven learning.

The goal of v0.2 is not to make better decisions, but to make the system **more honest about what it knows, what it does not know, and when human deliberation is mandatory**.

This document freezes the **design intent** of v0.2. Any deviation requires an explicit version change.

---

## 2. Non-Negotiable Principles (Carryover + New)

* Decision-support only; humans remain responsible
* Risk and confidence are distinct and must be shown separately
* No prediction, optimization, or learning from outcomes
* Explicit uncertainty is preferable to false safety
* Accumulation is fast; forgiveness is slow
* Past decisions are immutable

New in v0.2:

* The system reasons about the **reliability of its own reasoning**
* Uncertainty is operationalized, not hidden

---

## 3. Core Concepts Introduced in v0.2

v0.2 introduces four epistemic primitives:

1. **ConfidenceState** — snapshot of epistemic certainty
2. **ConfidenceEvent** — human adjustment to confidence
3. **MemorySignals** — unresolved historical patterns
4. **Escalation** — mandatory human discussion trigger

These concepts influence *how decisions are framed*, not *what decisions are made*.

---

## 4. ConfidenceState

### 4.1 Definition

A `ConfidenceState` represents AVAIL’s assessed certainty in the reliability of its own reasoning for a specific decision context at a specific time.

Confidence is contextual, time-indexed, and explainable.

### 4.2 Structure

```
ConfidenceState
├─ baseline_confidence
├─ human_adjustments
├─ memory_effects
└─ temporal_effects
```

### 4.3 Confidence Bands

Confidence is expressed in bands:

* HIGH
* MEDIUM
* LOW

Numeric precision is intentionally avoided.

---

## 5. Baseline System Confidence

Baseline confidence is computed **before** decision logic and reflects evidence quality only.

### Dimensions:

1. Data completeness
2. Data consistency
3. Data recency
4. Context stability

Rules:

* HIGH requires no major weakness
* LOW is triggered by any severe weakness
* MEDIUM otherwise

Baseline confidence must include plain-language drivers.

---

## 6. ConfidenceEvent (Human Input)

### 6.1 Definition

A `ConfidenceEvent` is an immutable, time-stamped human assertion that modifies confidence without altering risk, data, or decisions.

### 6.2 Rules

* Humans may only apply bounded deltas
* Confidence cannot be set directly
* Every event requires justification and attribution
* Events are append-only

### 6.3 Decay

All human confidence decays over time unless explicitly reaffirmed. Decay reflects contextual drift, not error.

---

## 7. Memory & Path Dependence

Memory captures unresolved patterns that affect confidence.

### Canonical MemorySignals:

* Repeated load stress
* Chronic volatility
* Unresolved fatigue
* Escalation without resolution
* Override patterns

Memory:

* influences confidence only
* never alters risk or decisions
* decays slowly

---

## 8. Effective Confidence (Derived)

Effective confidence is derived as:

```
Effective Confidence =
  Baseline Confidence
+ Human Adjustments (decayed)
− Memory Burden
− Temporal Decay
```

Effective confidence is surfaced to humans with explicit drivers.

---

## 9. Escalation Semantics

### 9.1 Trigger

Escalation occurs if and only if:

* Risk is HIGH
* Effective confidence is LOW

### 9.2 Meaning

Escalation indicates that the system cannot reliably recommend without human deliberation.

It is not an error, block, or alarm.

### 9.3 Escalation Output Requirements

When escalation occurs, AVAIL must explicitly surface:

* that discussion is required
* why risk is high
* why confidence is low
* which assumptions are fragile

No “safe” option may be implied.

---

## 10. Narrative Contract

When escalation is present, the narrative must include a dedicated section early in the output.

Tone must be:

* calm
* factual
* non-judgmental

Escalation persists until risk or confidence materially changes.

---

## 11. Overrides and v0.2

Overrides:

* do not invalidate decisions
* do not change risk logic
* may contribute to future confidence memory

Overrides are facts about human judgment, not system failure.

---

## 12. Explicit Non-Goals

v0.2 explicitly does not:

* predict injuries
* learn from outcomes
* optimize availability
* rank options automatically

Post-hoc analysis is allowed only for evaluation and governance.

---

## 13. Version Discipline

* v0.1 decisions remain unchanged
* v0.2 applies only to new decisions
* Semantic changes require a new version

---

## 14. Design Validation

This design has been stress-tested against realistic scenarios, including:

* high risk / low confidence cases
* stale human judgment
* override-heavy contexts
* false calm after volatility

The model consistently avoids false certainty and false safety.

---

## 15. Final Statement

AVAIL v0.2 is designed to say:

> “This is what we believe, this is how sure we are, and this is why we must talk.”

It is intentionally conservative, explicit, and human-respecting.

If the system ever feels cleverer than it is honest, it has failed.

