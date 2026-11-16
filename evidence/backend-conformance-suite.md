---
name: Every sandbox backend passes one conformance suite
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Define a small sandbox interface (run a command, write a file, read a file) and a fixed conformance test suite that every backend must pass before runs on it count.

## Sources
- notes/items/gh-ukgovernmentbeis-inspect-ai.md: Inspect AI util/_sandbox self_check.py; read, not run

## History
- 2026-11-16 b24: created from Inspect AI
