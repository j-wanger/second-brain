---
name: Measure queue arrival rate against service rate first
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
Before changing a merge queue, measure how fast changes arrive against how fast CI can validate them, then place every required check in a tier.

## Sources
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: the post's first step

## History
- 2026-11-16 b40: created from Tian Pan's merge-queue post
- 2026-11-16 f-b40: Sources line limited to the post (verifier b40, log 5788): the ledger reading is a project's land records
