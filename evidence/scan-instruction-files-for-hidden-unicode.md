---
name: "Scan agent instruction files for hidden Unicode at session start"
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
At session start, scan agent instruction and config files, including untracked ones that never reach review, for hidden and bidirectional Unicode and fail on a hit; shell-exec keyword shapes only warn, since plain text bypasses them.

## Sources
- sources/repos/fallow-rs__fallow.md: scripts/scan-hidden-unicode.py; SECURITY.md calls it defense in depth, not a trust boundary, since whoever can write these files can edit the hook

## History
- 2026-11-17 b125: created from the fallow repo study
