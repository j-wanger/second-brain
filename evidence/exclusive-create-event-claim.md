---
name: Claim an event by exclusively creating a marker named by its hash
kind: technique
attached_to:
  - {to: recheck-staleness-under-the-claim, as: technique}
---
When several processes receive the same event, each tries to create a marker file named by the SHA-256 of the event id with exclusive create; only the one that succeeds acts. Prune markers older than a day.

## Sources
- sources/repos/umputun__revdiff.md: plugins/opencode/v2/claims.ts, so one human review opens per plan event; read, not run

## History
- 2026-11-18 b161: created from the revdiff repo note
