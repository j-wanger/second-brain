---
name: Many agent failures hit an environment barrier
kind: finding
attached_to:
  - {to: separate-environment-faults, as: evidence+}
---
About 40% of agent failures in leaderboard runs hit an environment barrier, such as a crashed browser or a missing file, as flagged by a model rubric.

## Sources
- notes/items/arxiv-org-abs-2510-11977.md: Holistic Agent Leaderboard log analysis
- notes/items/hal-cs-princeton-edu.md: about 40% of failed tasks hit an environment fault such as a crashed browser or missing file

## History
- 2026-11-16 b16: created from the Holistic Agent Leaderboard
- 2026-11-16 f-b16: statement and name no longer say the failures were environment rather than agent errors (verifier b16: the source says only that they hit a rubric-detected environment barrier)
- 2026-11-17 b69: attached the HAL site note
- 2026-11-19 b169: moved from check-the-scoring-instrument to separate-environment-faults (consolidation): member of the new idea separate-environment-faults
