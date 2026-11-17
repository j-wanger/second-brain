---
name: Redundant re-verification cost 18x with no success gain
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
In coding-agent traces, redundant verification was carried in tool calls: runs at level 3 or above cost 18x the clean median with no success gradient.

## Sources
- notes/items/arxiv-org-abs-2608-01347.md: levels annotated by a condition-blind LLM judge over 2,801 traces, 84.9% agreement within tolerance

## History
- 2026-11-16 b59: created from the prompt-induced waste benchmark
