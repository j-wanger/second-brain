---
name: Sample by hash so the same subset repeats across variants
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
When subsampling items to save cost, hash a domain string plus the item id instead of calling a random source, so the same items are in or out at a given rate for every variant and paired tests stay possible.

## Sources
- notes/items/gh-langfuse-langfuse.md: Langfuse's evaluator sampling hashes with SHA-256 and keeps 53 bits; the paired-test use is the note's; unmeasured
- sources/repos/Arize-ai__phoenix.md: Phoenix online evals sample deterministically keyed on the trace, so equal rates select the same traces and a lower rate's selection is a strict subset of a higher one's (unmeasured)

## History
- 2026-11-16 b22: created from Langfuse
- 2026-11-17 b88: Sources line from the Phoenix repo; statement unchanged
