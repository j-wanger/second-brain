---
name: Write one thin run-only harness per domain; the model writes the rest
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
For each non-native domain (a compiler, a database), write one thin harness, about 30 minutes, that only runs the program and returns its output; the model writes all input generators and oracles.

## Sources
- notes/items/arxiv-org-abs-2610-34487.md: study design

## History
- 2026-11-16 b56: created from the property-test writers study
