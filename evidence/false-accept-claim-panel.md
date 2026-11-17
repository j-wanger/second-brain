---
name: Gate a verifier on known-true and known-false claims of every kind
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Test a claim verifier as a classifier: run a known-true and a known-false claim of every kind on each reference artifact, and fail CI on any false accept.

## Sources
- notes/items/gh-2akouwu-reverify.md: benchmarks/verifier_matrix.py

## History
- 2026-11-16 b44: created from the reverify repo; scores the checker on cases it must reject, not one reference
