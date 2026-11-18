---
name: Claim an event by exclusively creating a marker named by its hash
kind: technique
attached_to:
  - {to: notify-owner-only-when-needed-or-ended, as: technique}
---
When several processes receive the same event, each tries to create a marker file named by the SHA-256 of the event id with exclusive create; only the one that succeeds acts. Prune markers older than a day.

## Sources
- sources/repos/umputun__revdiff.md: plugins/opencode/v2/claims.ts, so one human review opens per plan event; read, not run

## History
- 2026-11-18 b161: created from the revdiff repo note
- 2026-11-18 f-b161: verifier b161 (log 21434): re-attached from recheck-staleness-under-the-claim to notify-owner-only-when-needed-or-ended (dedupe alerts by event id): the technique makes no staleness judgment; it dedupes one event so the person is interrupted once
