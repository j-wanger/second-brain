---
name: Hash the test data and runner at setup, compare at the end
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Take SHA-256 hashes of the visible tests and the test runner at setup and compare them at the end; a missing file counts as modified. A deterministic, almost free tamper flag.

## Sources
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie file edit check, sec 2.5

## History
- 2026-11-16 b17: created from EvilGenie
