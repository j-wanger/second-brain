---
name: Answer-key errors capped a memory benchmark's score below 100%
aliases: [score ceiling, wrong gold answers]
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An audit of 1,540 scored questions found 99 score-corrupting answer-key errors, so the ceiling is 93.57%. One system reported category scores above those ceilings, possible only with credit for matching wrong gold answers.

## Sources
- notes/items/dev-to-penfieldlabs-we-audited-locomo-64-of-the-answer-key-is-wrong-and-the-judg.md: LoCoMo audit, mostly by an LLM with an undescribed human review; vendor authors who sell agent memory; the count is unverified beyond two records read
- sources/repos/dial481__locomo-audit.md: repo study: 99 of 1,540 questions (6.4%), so a perfect system tops out near 93.6%; audit by a model with human review, adversarial category excluded

## History
- 2026-11-16 b20: created from the LoCoMo audit post
- 2026-11-17 b121: Sources line from the locomo-audit repo study
