# AVAIL Decision Contract — v0.1

AVAIL v0.1 provides decision support for player availability and workload
under uncertainty.

## Guaranteed Behaviors

- Evaluates load across multiple dimensions (acute, cumulative, recovery, volatility)
- Applies hard safety constraints before preferences
- Prefers constrained availability over rest when safe
- Uses forward scenario simulation to compare near-term consequences
- Produces deterministic, explainable decisions
- Does not predict performance or injury
- Does not output probabilities or scores

## Explicit Non-Goals

- Medical clearance
- Squad selection optimization
- Performance prediction
- Automated decision enforcement

## Philosophy Lock

Rest is treated as non-availability.
Limited roles are preferred when risk can be contained.

Any change that violates these guarantees requires a new rule version.

