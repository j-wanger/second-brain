---
name: Check-weakening detectors on held-out PRs
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
  - {to: holdout-matches-the-claim, as: evidence+}
---
On 98 held-out PRs, deterministic detectors scored precision and recall of 3/5 and 3/8 for removed tests, 2/3 and 2/5 for removed assertions, and 5/6 and 5/6 for added suppressions; the tuned development split overstates precision.

## Sources
- sources/repos/MykytaStel__repopilot.md: tests/integrity/REPORT.md, repopilot 0.23.0, evaluated once; one labeler that also wrote the detectors, wide intervals

## History
- 2026-11-17 b99: created from the RepoPilot repo study
