---
name: Audit proposed harness code for task names with a regex
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Ban benchmark task names in proposed harness code, and enforce it with a deterministic regex check over each proposal rather than trusting the instruction's wording.

## Sources
- notes/items/gh-stanford-iris-lab-meta-harness.md: the skill says never mention task names; the paper used regex audits; the note proposes the regex check as cheaper than trusting the wording

## History
- 2026-11-16 b32: created from the Meta-Harness repo
