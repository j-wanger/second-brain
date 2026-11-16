---
name: Stale result history silently degraded test selection
kind: finding
attached_to:
  - {to: memory-fit-for-use, as: evidence+}
---
When a history-based test selector's results listener lagged, new or fixed tests did not run until it caught up; past an hour of lag, results were lost and selection mostly ran tests already flaky or failing everywhere.

## Sources
- notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md: the selection rule, recall and miss rate are not reported

## History
- 2026-11-16 b34: created from the test impact analysis post
