---
name: Match findings to gold one to one, by whether one fix addresses both
kind: technique
attached_to:
  - {to: state-the-score-definition, as: technique}
---
Match a candidate to a gold finding only in the same file, when fixing one would substantially address the other, ignoring suggested fixes. For precision, a candidate claims one unclaimed gold finding at most, so duplicates cannot farm credit.

## Sources
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench matcher.ts (a model matcher in chunks of 10) and methodology 6.2.4; any match still counts for recall
- notes/items/gh-withmartian-code-review-benchmark.md: its judge lets one candidate match several golden comments, each a true positive, and ignores confidence; the note proposes a one-match cap (effect on rankings not measured)

## History
- 2026-11-16 b29: created from the ReviewBench post
- 2026-11-17 b72: Sources line from Martian's Code Review Bench
- 2026-11-18 b152: Sources line from the ReviewBench repo study
- 2026-11-18 f-b152: verifier b152 (log 20318): the same repository's same claim is already cited on this item: the ReviewBench post note already cites matcher.ts (a model matcher in chunks of 10); review-bench__ReviewBench line removed; statement unchanged
- 2026-11-19 b169: moved from check-the-scoring-instrument to state-the-score-definition (consolidation): member of the new idea state-the-score-definition
