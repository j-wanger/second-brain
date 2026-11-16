---
name: Extra reviewer effort grew one finding category as its precision fell
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
As one reviewer model's effort rose from low to xhigh, its "test gap" findings grew from 48 to 155 while their precision dropped from 42% to 20%, a shift the near-flat overall F2 did not show.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: reports/full-r123, three passes over 50 PRs

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
- 2026-11-16 f-b37: renamed (verifier b37, log 4981): the source never calls the findings speculative, and whether they are most of the growth is not given; slug kept; statement unchanged
