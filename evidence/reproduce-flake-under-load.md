---
name: Reproduce a flake under load before and after the fix
aliases: [load reproduction, flake fix acceptance]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Reproduce a flake under load before fixing it (96 copies on 32 cores, or CPU caps of 25%, 12% and 6%), then show the count drop: one test went from 14 failures in 288 runs to 0 in 1,152.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: Bun's fix lanes; one test reported
- notes/items/konghq-com-blog-engineering-how-we-used-agentic-ai-to-fix-kong-gateways-flakiest.md: the note recommends measuring the base rate under suite-like parallel load before the fix (inferred); Kong's orchestrator first downloads the test's recent failure logs
- notes/items/arxiv-org-abs-2310-12132.md: starve the run beside CPU hogs or with parallel jobs well above core count, 30 to 50 runs, and compare failure counts before and after the fix with an exact test (inferred; mild flakes may need more runs)
- notes/items/doi-org-10-1145-3476105.md: reproduce a flake fix beside a CPU hog, many runs before and after the fix, not alone (the note's application of Shaker)

## History
- 2026-11-16 b8: created from Bun's flaky-tests list
- 2026-11-16 b15: Sources line from Kong's flaky-test post; statement unchanged
- 2026-11-16 b16: Sources line from the computational-resources flaky-test study; statement unchanged
- 2026-11-16 b35: Sources line added from the flaky-test survey
