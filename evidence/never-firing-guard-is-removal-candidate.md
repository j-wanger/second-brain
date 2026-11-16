---
name: A guard that never fires over N runs is a removal candidate
kind: technique
merged_into: per-guard-fire-and-precision
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Beside the outcome gate, add a use gate: count from transcripts how often each guard, hook or rule fires, and make one that never fires over N runs a candidate for removal.

## Sources
- notes/items/arxiv-org-abs-2611-03434.md: the note's application of the reverted citation helper; unmeasured

## History
- 2026-11-16 b34: created from CLEO
- 2026-11-16 m-b31: merged into per-guard-fire-and-precision (b33, older): the same technique, counting each guard's fires and retiring one that never fires; created in parallel by lanes b33 and b34
