---
name: Judge a stop only when the session changed the repo, and dedupe on deterministic lines
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Judge a session at stop only if it dirtied a source path or moved HEAD since its last stop, and deduplicate verdicts per session on the deterministic lines alone, so a changing classifier note does not repeat old findings.

## Sources
- sources/repos/smixs__code-quality.md: scripts/lib/hooks.ts; the first stop of a clean session records HEAD and allows; unmeasured

## History
- 2026-11-18 b156: created from the code-quality repo study
- 2026-11-18 f-b156: verifier b156 (log 20831): technique moved from advise-not-gate-quality-checks to enforce-advice-at-action-points, beside lint-changed-lines-only; scoping stop verdicts to sessions that changed the repo decides when a check applies and does not carry out advising instead of blocking; statement unchanged
