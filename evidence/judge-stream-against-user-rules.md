---
name: Check a streaming reply against the user's rules while it streams
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Every 600 characters of a streaming reply, ask a judge in parallel whether the reply's tail breaks each user rule; only a confident yes in active mode aborts it, and a slow, unsure or unavailable judge lets it through.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/semantic-ttsr.md; the stream never waits and one check is in flight at a time (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
