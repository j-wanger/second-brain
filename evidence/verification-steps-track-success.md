---
name: Runs with explicit verification steps succeeded more often
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
In leaderboard logs, explicit verification steps went with 13-87% higher success, and recovering from a failed tool call made success 1.5-4x more likely.

## Sources
- notes/items/arxiv-org-abs-2510-11977.md: Holistic Agent Leaderboard log analysis; correlation only, and what counted as verification is not stated in the note
- notes/items/hal-cs-princeton-edu.md: the same HAL log analysis; correlational, from model-read logs

## History
- 2026-11-16 b16: created from the Holistic Agent Leaderboard
- 2026-11-17 b69: attached the HAL site note
