---
name: Re-injecting pinned rules after compaction restored compliance
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Copying the rules into a buffer exempt from compaction and re-injecting it verbatim after each compaction (about 47 tokens) returned violation to 0% for all models and strategies, with 99% of allowed actions still completed.

## Sources
- notes/items/arxiv-org-abs-2606-22528.md: Sec. 7 Constraint Pinning; untested on large rule sets

## History
- 2026-11-16 b65: created from the governance-decay (compaction) paper
