---
name: A stop hook queues its report and the next prompt delivers it once
kind: technique
attached_to:
  - {to: advise-not-gate-quality-checks, as: technique}
---
The stop hook never blocks the turn: it queues its report per session, and the next prompt-submit hook injects it once as added context, cut to 9000 characters with a pointer to the full report file.

## Sources
- sources/repos/smixs__code-quality.md: scripts/lib/hooks.ts; the host takes up to 10 000 characters of hook context; unmeasured

## History
- 2026-11-18 b156: created from the code-quality repo study
