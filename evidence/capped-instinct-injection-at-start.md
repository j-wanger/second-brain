---
name: Inject a few high-confidence lessons at session start under a character cap
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
At session start inject at most 6 learned lessons with confidence 0.7 or more, ranked by confidence plus a relevance boost for the project's stack, with the whole injected context capped at 8000 characters and a truncation marker.

## Sources
- sources/repos/affaan-m__ECC.md: scripts/hooks/session-start.js (unmeasured)

## History
- 2026-11-17 b110: created from the ECC repo study
