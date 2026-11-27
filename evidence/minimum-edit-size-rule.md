---
name: "One loop requires each candidate to target several tasks or enough headroom"
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
One loop makes each candidate declare the failure clusters it targets, covering at least 2 tasks or 0.06 headroom, holding that a single-task edit's aggregate gain sits below run-to-run noise; a narrow fix can still be checked directly.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/hypotheses.py; written after every edit aimed at one task; unmeasured

## History
- 2026-11-18 b156: created from the cap-evolve repo study
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
