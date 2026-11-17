---
name: A cleanup skill read a missing caller as unowned and deleted needed code
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
A cleanup skill revision that kept code reached by a first-class positive test passed 8/8 runs against 7/8 for the released version, whose one failure read a missing caller as unowned and deleted a needed branch and its test.

## Sources
- sources/repos/MrZoyo__deslop-GPT.md: evals/release-smoke v0.3.2 candidate; four known development cases, two runs each, 16 calls, no without-skill baseline

## History
- 2026-11-17 b99: created from the deslop repo study
