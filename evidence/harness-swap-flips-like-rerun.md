---
name: Swapping the harness flipped no more tasks than a rerun
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On the 45 hardest SWE-bench Verified tasks, a rerun and a harness swap each flipped 13% of tasks; harness wins did not repeat (5 same, 7 opposite, p = .77), while model-swap wins did (10 of 15).

## Sources
- notes/items/arxiv-org-abs-2610-04433.md: sec. 4.2; one benchmark
- conflicts with: model-scaffold-interaction

## History
- 2026-11-16 b18: created from What Does a Harness Buy?
- 2026-11-16 f-b18: first-run-and-whole-bands detail moved to first-run-is-the-score (verifier b18)
