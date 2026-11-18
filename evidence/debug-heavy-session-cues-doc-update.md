---
name: Score recent sessions for debugging and cue a doc update
kind: technique
attached_to:
  - {to: knowledge-moves-between-layers, as: technique}
---
At session start, score the last 3 session logs for debugging intensity (edit-build cycles x10, debug prompts x5, +30 past 5 builds, capped at 100); at 50 or more, prompt the agent to write lessons into the context docs.

## Sources
- sources/repos/arisvas4__codified-context-infrastructure.md: context-drift-check.py, run by the same session-start hook as the drift check; threshold chosen, unmeasured

## History
- 2026-11-17 b115: created from the Codified Context companion repo; the store held the debugging cue only as a side note on the drift technique
