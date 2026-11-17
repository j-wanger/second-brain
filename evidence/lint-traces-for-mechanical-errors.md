---
name: Count mechanical trace errors with code, not a judge
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Scan each run's trace with a script for the error kinds code can see: tool errors with status codes, timeouts, resource exhaustion, malformed tool calls and repeated identical calls. Count them per run instead of asking a model judge.

## Sources
- notes/items/arxiv-org-abs-2505-08638.md: the note's proposal from TRAIL's taxonomy, unbuilt; count them in existing logs before building

## History
- 2026-11-17 b76: created from TRAIL
