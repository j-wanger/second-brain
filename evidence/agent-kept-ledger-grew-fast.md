---
name: An agent-kept prose ledger in the repository grew fast
kind: finding
attached_to:
  - {to: bound-durable-records, as: evidence-}
---
An in-repository prose campaign ledger kept by agents took 118 commits in 11 days and grew from 53 KB to 93 KB in one week, after an earlier compaction to about 11 KB.

## Sources
- notes/items/gh-openclaw-openclaw-blob-main-test-test-audit-ledger-md.md: one ledger file, one maintainer working through agents; the ledger already keeps pointers to PRs, which hold the full proof

## History
- 2026-11-16 b38: created from the test-audit ledger
- 2026-11-16 f-b38: evidence+ on bound-durable-records changed to evidence- (verifier b38, log 5163): the ledger already stores pointers to PRs rather than copies, so its growth limits, not supports, pointers as the bound
