---
name: A high-recall rule labeler had low precision on a rare class
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A rule labeler built for recall had authorization precision of 9/95; real unsupported authorization was rare, 9 of 5,609 development summaries, while invented restrictions replicated across three models.

## Sources
- sources/repos/Chuw1__handoff-audit.md: v0.3.10 development batch

## History
- 2026-11-17 b90: created from the handoff-audit repo
