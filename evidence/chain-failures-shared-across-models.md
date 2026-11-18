---
name: Ten models failed and passed the same chains
kind: finding
attached_to:
  - {to: failures-correlate-across-models, as: evidence+}
---
Of 280 chains, 16% were completed by none of ten models on the first attempt and 16% by all ten, against fewer than one chain expected if their failures were independent.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: first attempts only; independence baseline from per-model rates

## History
- 2026-11-17 b113: created from the BOBA-bench repository
