---
name: Spec-only assertions raised bug detection, but only to about 30%
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Rewriting assertions from the task description with the code hidden raised detection about 6.6 points on average, best case 1% to 28.6%, ceiling about 30%, and only in mutation-selected suites.

## Sources
- notes/items/arxiv-org-abs-2609-09315.md: Table VI; inputs were known to trigger the fault, so an upper bound; small Python tasks

## History
- 2026-11-16 b27: created from the traditional test criteria study
