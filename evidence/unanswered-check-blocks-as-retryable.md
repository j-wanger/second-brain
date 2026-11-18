---
name: A check the service did not answer blocks as retryable
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When a check cannot get an answer from its service (an outage or rate limit), mark the finding blocking and retryable, with advice naming when to re-run, instead of a fix or a pass.

## Sources
- sources/repos/github__gh-actions-lock.md: a lockfile tool's MarkRetryable sets error severity and 'couldn't verify; ' plus re-run advice; the finding blocks until a re-run gets an answer

## History
- 2026-11-17 b128: created from the gh-actions-lock repo study
