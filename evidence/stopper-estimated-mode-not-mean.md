---
name: A stopping rule's estimand missed the mean on ordinal scores
kind: finding
attached_to:
  - {to: stop-repeats-on-the-decision, as: evidence+}
---
Replayed under 15 shuffled item orders per cell, every ordering stopped, saving 89.1% of trials on average with interval coverage 103/135; ordinal cells failed coverage (0/15 in one) because the stopper estimated the mode, not the mean.

## Sources
- sources/repos/UKGovernmentBEIS__optstop.md: paper/validation/consistency, one real eval log per cell; full binary and continuous coverage is partly a delta_cap artefact, not calibration evidence

## History
- 2026-11-17 b107: created from the optstop repo study
