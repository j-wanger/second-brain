---
name: Restore a cancelled turn the backend did not keep
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When the backend does not persist a turn the user cancelled, carry a one-shot restore block in the next prompt with the cancelled request and partial answer, each capped at 2000 characters.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: soft-stop.md and replay.py (unmeasured)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
