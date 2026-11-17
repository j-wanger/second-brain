---
name: AI reviewers missed most runtime-proven defects
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
---
Replaying 236 real PRs from five products, 141 of 202 user-facing defects the PRs introduced were found by no default-config AI reviewer (70%); the missed share ranged from 58% to 100% per product.

## Sources
- notes/items/heal-dev-benchmark.md: vendor-run; bots had no brief, an LLM judge with no agreement figure did the matching, and the comparison is uneven (whole running product against a diff)

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark
