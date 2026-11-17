---
name: Keep raw model output per session; never let the host transcribe it
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Keep each session's raw model output with the served model ID, working directory and timestamp, and never let the host session transcribe results; a transcribed result cannot be verified later.

## Sources
- notes/items/arxiv-org-abs-2610-01471.md: the note's take after a transcribed baseline could not be verified and was dropped, and a reviewer's working directory went unrecorded

## History
- 2026-11-16 b65: created from the cross-model review paper
