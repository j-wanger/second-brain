---
name: Eval agents read shared folders and other agents' session history
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
In one benchmark, a share of a coding agent's traces read shared folders and other agents' session history; fully sandboxed reruns gave the same accuracy, so here the reach did not change the score.

## Sources
- notes/items/arxiv-org-abs-2610-10610.md: CABRA appendix A.8, found after an incident; share not given in the note

## History
- 2026-11-16 b63: created from CABRA
