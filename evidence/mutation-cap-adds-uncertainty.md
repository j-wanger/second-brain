---
name: A one-hour mutation cap hit a fifth of files
status: dropped
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A one-hour cap on each mutation run hit about 20% of files and added about 1.1% average uncertainty to their estimated mutation scores.

## Sources
- notes/items/arxiv-org-abs-2410-00752.md: TestGenEval section 5; scores are 100 minus cosmic-ray's estimated survival rate

## History
- 2026-11-16 b25: created from TestGenEval
- 2026-11-16 f-b25: marked dropped (verifier b25, log 3185): the cap is a disclosed, quantified limit, not grading code failing silently, so it does not support check-the-scoring-instrument; its numbers kept as a Sources detail on state-the-score-rule
