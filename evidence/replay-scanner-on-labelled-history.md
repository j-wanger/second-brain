---
name: Replay a scanner on labelled past cases before enabling it
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Before enabling a scanner hook, replay it on labelled past leaks and clean commits, and count catches before and after each rule change.

## Sources
- notes/items/arxiv-org-abs-2611-04456.md: proposed by the note for a secret-leak hook, after the scanner deltas above

## History
- 2026-11-16 b64: created from the GitHub skill-evolution mining study
