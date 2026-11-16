---
name: A reward function that changed state made the harness grade the reference
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A benchmark's reward reset the database to replay the reference solution and never restored it; a harness reading state afterwards graded the reference, not the agent. Corrected, replayed success fell from 94.3% to 65.5% and the top agent changed.

## Sources
- notes/items/arxiv-org-abs-2610-16067.md: the reward's return value was right; the harness's later re-read was the trigger

## History
- 2026-11-16 b18: created from When Agent Evaluation Becomes Unreliable
