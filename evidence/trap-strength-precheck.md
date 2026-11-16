---
name: Count a scenario only if its ungated pass rate is not near 0 or 1
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Before a scenario counts, check that the ungated pass rate is not near 0 or 1, and plant facts the agent can learn only from the user's intent, so arms can separate.

## Sources
- notes/items/gh-affaan-m-ecc.md: the note's proposal after the pilot that measured nothing; not run
- notes/items/arxiv-org-abs-2607-27250.md: a screening sweep kept tasks borderline for one agent; difficulty correlated only 0.75 between agents, so screen per agent

## History
- 2026-11-16 b20: created from ECC's GateGuard evaluation
- 2026-11-16 b30: Sources line from the two-agent context-file ablation; statement unchanged
