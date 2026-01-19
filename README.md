AVAIL

Availability & Load Decision System

AVAIL is a decision-centric system designed to support player availability and workload decisions in professional sport contexts, using cricket as the initial reference domain.

The system formalizes how teams reason about load, recovery, constraints, and risk tradeoffs when deciding whether a player can be made available for upcoming matches — without predicting performance or injuries.

AVAIL is explicitly human-in-the-loop and assumption-driven.

What AVAIL Is

AVAIL is an analyst-first decision support engine that:

Models decision-relevant load, not physiology

Separates acute load, cumulative fatigue, recovery debt, and volatility

Supports multi-format load interaction (Tests / ODIs influencing T20 decisions)

Produces defensible availability recommendations with explicit constraints

Preserves rationale, assumptions, and overrides for auditability

AVAIL answers questions like:

Is this player available for the next match?

If available, under what usage constraints?

What risks are being accepted or avoided if we play vs rest?

How does today’s decision affect options in the next few matches?

What AVAIL Is Not

AVAIL is not:

A performance prediction system

An injury prediction model

A squad optimization or “best XI” selector

A fitness or readiness scoring engine

An automated decision maker

There are no black-box models, no AI hype, and no hidden assumptions.

Design Principles

Decision support over prediction

Explicit assumptions over false precision

Rules and rationale over opaque scores

Human authority over automation

Auditability over convenience

If a value cannot be explained in plain language, it does not belong in the system.

System Scope (Initial)

Primary horizon: Short- to medium-term availability (next match to next tournament phase)

Anchor format: T20, with Test/ODI load spillover

Inputs:

Objective workload events (matches, roles, travel)

Declared subjective inputs (fatigue, soreness, mental load)

Outputs:

Availability status

Usage constraints

Risk direction summaries

Rationale traces

Override records

Architecture Overview

AVAIL is built as a domain-first Python system:

Core decision logic runs independently of any API

PostgreSQL is used for append-only institutional memory

FastAPI (optional) acts only as a thin delivery layer

Rules are encoded as versioned, inspectable logic, not configuration magic

The system is intentionally boring, explicit, and testable.

Status

This repository contains the core decision engine and supporting domain models.

UI, integrations, and persistence layers are intentionally minimal or absent until the decision logic is proven correct and credible.

Philosophy

AVAIL does not try to be “smart”.

It tries to be honest.

