---
name: Remind an agent of an unused tool on a doubling threshold
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When a session keeps using text search and never the specialised tool, append one factual reminder line after 3 searches; the threshold then doubles (3, 6, 12), and a call to the tool resets the count.

## Sources
- sources/repos/DeusData__codebase-memory-mcp.md: hook_augment.c drift reminder; unmeasured

## History
- 2026-11-17 b91: created from the codebase-memory-mcp repository
