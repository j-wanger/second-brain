---
name: Match findings to gold one to one, by whether one fix addresses both
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Match a candidate to a gold finding only in the same file, when fixing one would substantially address the other, ignoring suggested fixes. For precision, a candidate claims one unclaimed gold finding at most, so duplicates cannot farm credit.

## Sources
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench matcher.ts (a model matcher in chunks of 10) and methodology 6.2.4; any match still counts for recall

## History
- 2026-11-16 b29: created from the ReviewBench post
