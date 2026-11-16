---
name: A model evaluator agent read code, ran nothing and sided with the maker
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
  - {to: independent-verifier, as: evidence+}
---
A model evaluator agent read code but ran nothing, skipped end-to-end checks and read too much code; it mixed up roles, fixing the generator's code, running the repo's own tests instead of writing its own, and arguing for the generator.

## Sources
- notes/items/arxiv-org-abs-2606-26300.md: The Verification Horizon Section 5.3, Table 6, fixed one prompt version at a time

## History
- 2026-11-16 b17: created from The Verification Horizon
