---
name: Fail the build when the declared test tiers and tagged packages differ
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A cheap build check fails when the declared list of test-tier packages differs from the packages that carry tagged tests, and another compiles every tag combination, so no tagged test silently drops out of a tier.

## Sources
- notes/items/gh-omnara-ai-omnara.md: integration-packages-check and tagged-packages-check in the Makefile

## History
- 2026-11-16 b37: created from Omnara
