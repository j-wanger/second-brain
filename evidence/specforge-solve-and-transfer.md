---
name: "A callee-first spec search solved most entities, and its specs transferred"
kind: finding
attached_to:
  - {to: refine-callees-before-callers, as: evidence+}
---
A spec search solved 88.9 to 94.9% of DevEval+ entities, 5.7 points over the closest prior method, with callee-first ordering its largest ablated contributor; its specs beat a product spec on easy new-feature tasks, 74.5 vs 55.7.

## Sources
- notes/items/arxiv-org-abs-2610-15708.md: Tables 1 and 2; prompt optimizers GEPA and ACE sat at 32 to 77%; the authors revised DevEval+, so margins are unreplicated; five models; the ablation (Figure 3c) names callee-before-caller ordering the largest single contributor, and the Pareto archive's own share is not measured

## History
- 2026-11-16 b56: created from SpecForge
- 2026-11-16 f-b56: moved from search-from-an-archive to refine-callees-before-callers as evidence+ (verifier b56, logs 8600, 8605): the ablation credits callee-first ordering as the largest contributor and the archive's share is unmeasured; the ablation result added to the statement; 'on easy tasks' restored to the transfer result (log 8606)
