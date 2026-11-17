---
name: The agent asking fewer clarifying questions scored higher
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
On personalized mobile tasks, one model asked about 0.4 clarifying questions per task and beat another that asked twice as many, so more questions did not buy a better result.

## Sources
- notes/items/arxiv-org-abs-2604-08455.md: KnowU-Bench; a two-model comparison, not a controlled ablation
- sources/repos/ZJU-REAL__KnowU-Bench.md: site insights, 44.2% success and 78.9% average score at 0.4 questions per task; one run per model

## History
- 2026-11-16 b66: created from KnowU-Bench; supports the targeted-question part of the idea, not a limit on asking
- 2026-11-17 b109: Sources line from the KnowU-Bench repo study
