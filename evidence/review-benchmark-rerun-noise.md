---
name: Identical code-review passes moved F2 by several points
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Identical passes of one code-review configuration on 50 PRs moved its F2 by a median 2.6 points, at most 7.5.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: three passes per configuration, bootstrap tie groups

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
- 2026-11-16 f-b37: 'more than the gap between many ranked configurations' dropped (verifier b37, log 4983): the note gives no such comparison
