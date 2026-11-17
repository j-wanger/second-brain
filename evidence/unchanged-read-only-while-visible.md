---
name: Answer "unchanged" to a re-read only while the earlier result is visible
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Reply that a file is unchanged only if its hash is unchanged and that read's exact result is still in the current model input; a write, a different range or a compacted-away result forces a real re-read.

## Sources
- sources/repos/HKUDS__nanobot.md: tools/file_state.py and filesystem.py; unmeasured

## History
- 2026-11-17 b94: created from the nanobot repo note
