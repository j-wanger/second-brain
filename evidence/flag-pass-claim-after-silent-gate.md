---
name: Warn on a pass claim after a gate errored or printed nothing
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Scan recent transcripts: when a gate command errored or printed nothing and a pass claim follows within 12 events, warn; words such as unverified or crashed suppress the warning.

## Sources
- notes/items/gh-yawlabs-ctxlint.md: checks/session/unverified-gate-claimed-clean.ts; the note suggests comparing claims with recorded exit codes instead of a transcript regex
- sources/repos/YawLabs__ctxlint.md: the deeper repo study reads the same session check; its stated defect is an agent treating a failed or silent gate as a pass (unmeasured)

## History
- 2026-11-16 b39: created from ctxlint
- 2026-11-17 b108: Sources line from the ctxlint repo study
