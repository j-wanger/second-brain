---
name: Adapt request concurrency only on rate-limit signals, by slow start then AIMD
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Raise model-call concurrency by doubling per clean round, then by a small step after the first cut; cut it by a factor on a rate-limit retry, debounced, reacting only to feedback that says something about the rate limit.

## Sources
- sources/repos/UKGovernmentBEIS__inspect_ai.md: design/adaptive-concurrency.md and util/_concurrency.py; defaults +5%, cut 0.8, 15 s cooldown; unmeasured

## History
- 2026-11-17 b107: created from the Inspect repo study
