---
name: Short team-knowledge skills let a reviewer catch what only insiders know
kind: finding
attached_to:
  - {to: diff-only-review-misses-outside-knowledge, as: evidence+}
---
Adding 4 short team skill files to a reviewer with repo and database access caught a skipped rollout step 3/3 against 0/3, an unplanted 409 frontend crash 3/3 against 0/3, and raised a migration issue from P1 to P0.

## Sources
- sources/repos/terzioglub__invoices-api.md: README results table; 3 runs per cell, one model, one app; the same people wrote the test PRs and the skills

## History
- 2026-11-18 b159: created from the invoices-api experiment repo
