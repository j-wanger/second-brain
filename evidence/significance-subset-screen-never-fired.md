---
name: A subset screen that required significance never fired
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A subset screen that killed a candidate only when significantly worse made 0 kills across 7 candidates (0/8 earlier) and cost 51 more rollouts than it saved: subset SEs of 0.11-0.17 exceeded real deltas of 0.02-0.09.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/subsample.py; one run of 7 candidates plus an earlier run of 8; the screen now kills only gross negatives and may never accept

## History
- 2026-11-18 b156: created from the cap-evolve repo study
