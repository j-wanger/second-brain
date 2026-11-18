---
name: Persist a quota breaker so a restart cannot clear it
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Keep a per-provider quota circuit breaker on disk, so a crash and restart cannot empty it and send the same doomed request again; a spent allowance switches to a fallback provider for a cooldown.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/shared/quota-cooldown.ts and docs/public/usage/quota-fallback.mdx; 30-minute cooldown for a spent allowance, 90-second for other refusals

## History
- 2026-11-18 b159: created from the claude-mem repo study
