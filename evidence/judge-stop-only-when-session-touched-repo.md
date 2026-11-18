---
name: Judge a stop only when the session changed the repo, and dedupe on deterministic lines
kind: technique
attached_to:
  - {to: advise-not-gate-quality-checks, as: technique}
---
Judge a session at stop only if it dirtied a source path or moved HEAD since its last stop, and deduplicate verdicts per session on the deterministic lines alone, so a changing classifier note does not repeat old findings.

## Sources
- sources/repos/smixs__code-quality.md: scripts/lib/hooks.ts; the first stop of a clean session records HEAD and allows; unmeasured

## History
- 2026-11-18 b156: created from the code-quality repo study
