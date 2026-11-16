---
name: Persisted state counts as cross-run only if a later run reads it
kind: technique
attached_to:
  - {to: attribute-by-run-boundary, as: technique}
---
For each state file a system writes, ask which later run reads it; state counts as a cross-run mechanism only when a later run actually reads it, and state with no reader is a cut candidate.

## Sources
- notes/items/arxiv-org-abs-2611-06946.md: codebook v1.1 tightening of C2(ii); the cut rule is the note's application

## History
- 2026-11-16 b34: created from the software-factory boundary study
