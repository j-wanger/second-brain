---
name: Code gates score zero before a rubric judge runs
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run deterministic gates before any model judge: a delivery that does not launch, times out or produces no parseable output scores zero, and only the rest go to the rubric judge.

## Sources
- notes/items/arxiv-org-abs-2610-13361.md: AgentSWE scoring

## History
- 2026-11-16 b52: created from AgentSWE
- 2026-11-17 b108: Sources line from the AgentSWE repo
- 2026-11-17 f-b108: AgentSWE repo Sources line removed (verifier b108, log 15382): the repo's gates are rules inside the judge's prompt, not code run before the judge; held as an Implementations line on grade-by-world-evidence
