---
name: Tag a flake whose failure text names a timing bound as load-bound
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When a test fails then passes on the same commit, tag it load-bound if its failure text names a timeout or timing bound: a deterministic string check that routes it to the fix for its class.

## Sources
- notes/items/arxiv-org-abs-2310-12132.md: proposed by the note for a flake ledger (unmeasured)
- notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md: a file whose duration sits near its per-file timeout is a timing-flake candidate (the note's inference)

## History
- 2026-11-16 b16: created from the computational-resources flaky-test study
- 2026-11-16 b34: Sources line from the Atlassian flakiness post
