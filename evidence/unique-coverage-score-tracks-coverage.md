---
name: A test-redundancy score mostly tracked plain coverage
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Unique-contribution scores ran from 2.70 to 17.05 across 11 models; the claim that more tests lower the score rested on one pair, while the score's rank correlation was -0.13 with test count and 0.66 with line coverage.

## Sources
- notes/items/arxiv-org-abs-2502-06556.md: MultiFileTest Table 5, Python only, no human baseline; the correlations are the note author's own check

## History
- 2026-11-16 b32: created from MultiFileTest
- 2026-11-16 f-b32: moved from small-gaps-need-intervals to check-the-scoring-instrument (verifier b32, log 4287): it is about what the metric measures, not run-to-run noise
