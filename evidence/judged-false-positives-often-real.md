---
name: A third of judged false positives were real issues
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence+}
---
Against a review benchmark's incomplete golden comments, a judge panel's "false positives" were checked by hand: 16 of 48 were real issues, so the printed precision understated reviewers.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: hand check of 48 only

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
- 2026-11-19 b169: moved from check-the-scoring-instrument to label-independent-of-compared-systems (consolidation): a third of hand-checked false positives were real issues the golden set lacked, so unlabelled finds scored as wrong
