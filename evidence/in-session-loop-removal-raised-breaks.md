---
name: Removing the in-session lint loop raised rule breaks
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
With lint rules kept but the in-session loop that feeds findings back removed, rule breaks rose from 0 to 8 of 48 runs (p = 0.001). The rule must be checked during the session, not only exist.

## Sources
- notes/items/gh-clirimajeti-codemyrules.md: single-author bench, mostly Claude models
- sources/repos/clirimajeti__agent-rules-bench.md: confirmatory ablation, 144 runs; the 8 breaks were all on one mechanical rule stated nowhere in prose

## History
- 2026-11-16 b14: created from codemyrules
- 2026-11-17 b119: Sources line from the agent-rules-bench repo study; statement unchanged
