# AVAIL v0.2 — Confidence Policy

## 1. Purpose of This Policy

This document defines **what confidence means**, **how it is formed**, **how it evolves over time**, and **how it must be used** within AVAIL.

This is a **policy document**, not an implementation guide.
Its purpose is to lock semantic intent so that future code, UI, and analytics do not drift.

---

## 2. Definition of Confidence (Non-Negotiable)

> **Confidence is the system’s assessed reliability of its own reasoning, not the likelihood of a favorable outcome.**

Therefore:

* Confidence ≠ risk
* Confidence ≠ probability
* Confidence ≠ correctness
* Confidence ≠ safety

Confidence communicates **epistemic certainty**, not desirability.

A decision may legitimately be:

* High risk, high confidence
* Low risk, low confidence
* High risk, low confidence
* Low risk, high confidence

Risk and confidence must always be surfaced **separately**.

---

## 3. Why Confidence Exists as a First-Class Concept

AVAIL operates in environments characterized by:

* incomplete data
* subjective human inputs
* non-stationary conditions
* strong path dependence

Therefore, AVAIL must reason not only about the world, but about **the quality of its knowledge of the world**.

Confidence is the mechanism by which AVAIL expresses uncertainty honestly and explicitly.

---

## 4. Structure of Confidence

Confidence is a **composite state** formed from three contributors:

1. System-derived baseline confidence
2. Human-injected confidence adjustment (delta)
3. Memory- and time-adjusted effects

Each contributor must be independently traceable.

---

## 5. System-Derived Baseline Confidence

System confidence is computed from **evidence quality**, not outcomes.

Relevant factors include (non-exhaustive):

* Data completeness
* Data consistency
* Data recency
* System stability / regime similarity

The output is a **confidence band** (e.g., High / Medium / Low), not a single opaque score.

System confidence must always be explainable in plain language (e.g., "Low due to stale and inconsistent data").

---

## 6. Human-Injected Confidence Adjustment (Delta)

Humans may adjust confidence, but only in a **bounded and accountable manner**.

### 6.1 Rules

* Humans may not set confidence directly
* Humans may only apply a bounded delta (e.g., +1 / –1 band)
* Every adjustment requires:

  * justification
  * identity / role
  * timestamp
* All adjustments are persisted and auditable

### 6.2 Rationale

This preserves:

* human judgment
* organizational learning
* accountability

while preventing silent authority capture.

---

## 7. Human Confidence Decay (Mandatory)

### 7.1 Principle

> **All human confidence inputs are time-bound and decay unless explicitly reaffirmed.**

Decay reflects **contextual drift**, not error.

### 7.2 Characteristics

* Human confidence decays more slowly than system-derived confidence
* Human confidence never remains permanently valid
* Decay does not imply the original judgment was wrong

### 7.3 Reaffirmation

Human confidence may be reaffirmed only by:

* explicit human review
* new justification
* new timestamp

Reaffirmation is a new confidence event, not a reset.

---

## 8. Temporal Behavior of Confidence

### 8.1 Decay

Confidence decays over time due to:

* data staleness
* regime change
* extrapolation distance
* aging human assumptions

Decay represents increasing uncertainty that past reasoning still applies.

### 8.2 Reaffirmation

Confidence may be reaffirmed by:

* arrival of new corroborating data
* explicit analyst review
* demonstrated stability across decisions

All reaffirmations must be explicit and logged.

---

## 9. Memory and Path Dependence

Confidence is modified by historical patterns, including:

* repeated overrides in similar contexts
* unresolved volatility or fatigue
* repeated escalation scenarios

Key asymmetry:

> **Accumulation is fast; forgiveness is slow.**

Confidence recovers gradually, even when current data appears clean.

---

## 10. Confidence in Decision Framing (Critical Rules)

### 10.1 Confidence Does Not Gate Decisions

AVAIL must never default to conservative actions solely due to low confidence.

Low confidence is **not safety**.

---

### 10.2 Escalation Rule (Mandatory)

When:

* Risk is high
* Confidence is low

AVAIL must:

* escalate to mandatory human discussion
* explicitly surface:

  * what is uncertain
  * why confidence is low
  * which assumptions are fragile

AVAIL must not suggest a “safe” option in this state.

---

### 10.3 Confidence as Framing, Not Control

Confidence influences:

* tone of explanation
* strength of language
* visibility of assumptions
* need for discussion

Confidence must not:

* suppress options
* override risk logic
* automate decisions

---

## 11. Confidence Provenance (Non-Optional)

Every confidence state must be decomposable as:

```
Confidence =
  System baseline
+ Human delta (if any)
± Memory effects
− Time decay
```

The system must always be able to answer:

* Why was confidence at this level?
* Who adjusted it?
* Has this happened before?

If this cannot be answered, confidence is invalid.

---

## 12. Low-Confidence Surfacing

Low confidence must be:

* visible
* named
* explained
* persistent

It must never be hidden in footnotes or implied indirectly.

---

## 13. Explicit Non-Goals

This policy does **not**:

* predict injuries
* score performance
* learn automatically from outcomes
* replace human responsibility

Post-hoc outcomes may be used for evaluation and learning, but not fed back directly into confidence computation.

---

## 14. Policy Status

* Applies to AVAIL v0.2 and later
* v0.1 decisions are not retroactively reinterpreted
* Any deviation requires a new policy version

---

## 15. Final Statement

Confidence in AVAIL is a statement of **epistemic humility**.

The system is designed to say:

> “This is what we believe, this is how sure we are, and this is why.”

Not:

> “This is what you should do.”

