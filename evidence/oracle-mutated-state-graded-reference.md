---
name: A reward function that changed state made the harness grade the reference
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A benchmark's reward reset the database to replay the reference solution and never restored it; a harness reading state afterwards graded the reference, not the agent. Corrected, replayed success fell from 94.3% to 65.5% and the top agent changed.

## Sources
- notes/items/arxiv-org-abs-2610-16067.md: the reward's return value was right; the harness's later re-read was the trigger
- sources/repos/JunjieChen0__SimGlot.md: README: 4,194 archived database passes against 2,883 on replay over 4,320 episodes; the correction moved each agent 24-34 points and changed which agent ranks strongest

## History
- 2026-11-16 b18: created from When Agent Evaluation Becomes Unreliable
- 2026-11-17 b96: Sources line from the SimGlot repo
