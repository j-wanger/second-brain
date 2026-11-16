---
name: A failure classifier must quote the failing assert, output and spec verbatim
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
A model that attributes test failures must copy the failing assert and observed output verbatim and quote the spec (at least 12 characters) for a contradiction; over 20% classifier breakage rejects the batch.

## Sources
- notes/items/gh-eth-sri-testsuitebench.md: failure_attribution.py, MIN_VERIFIABLE_QUOTE

## History
- 2026-11-16 b27: created from TestSuiteBench
