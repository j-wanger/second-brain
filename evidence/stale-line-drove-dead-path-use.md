---
name: A stale instruction line drove dead-path use while fix rates stayed equal
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
A stale line in an agent instruction file drove dead-path tool calls in 78/80 (command) and 55/80 (procedure) runs, and 0 when corrected, while fix rates were equal in every arm.

## Sources
- notes/items/arxiv-org-abs-2611-09802.md: Tables II and III; two models in one agent CLI, 732 runs over 22 bugs; the only effort cost was one model on the command case, 7.8 vs 5.8 calls, exploratory

## History
- 2026-11-16 b34: created from the stale instruction files study
