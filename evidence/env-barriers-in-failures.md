---
name: Many agent failures were environment failures
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
About 40% of agent failures in leaderboard runs hit an environment barrier, such as a crashed browser or a missing file, rather than an agent error.

## Sources
- notes/items/arxiv-org-abs-2510-11977.md: Holistic Agent Leaderboard log analysis

## History
- 2026-11-16 b16: created from the Holistic Agent Leaderboard
