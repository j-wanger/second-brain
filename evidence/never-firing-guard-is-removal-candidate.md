---
name: A guard that never fires over N runs is a removal candidate
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Beside the outcome gate, add a use gate: count from transcripts how often each guard, hook or rule fires, and make one that never fires over N runs a candidate for removal.

## Sources
- notes/items/arxiv-org-abs-2611-03434.md: the note's application of the reverted citation helper; unmeasured

## History
- 2026-11-16 b34: created from CLEO
