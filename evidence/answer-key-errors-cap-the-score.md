---
name: Answer-key errors capped a memory benchmark's score below 100%
aliases: [score ceiling, wrong gold answers]
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: measure-labeller-agreement, as: evidence+}
---
An audit of 1,540 scored questions found 99 score-corrupting answer-key errors, so the ceiling is 93.57%. One system reported category scores above those ceilings, possible only with credit for matching wrong gold answers.

## Sources
- notes/items/dev-to-penfieldlabs-we-audited-locomo-64-of-the-answer-key-is-wrong-and-the-judg.md: LoCoMo audit, mostly by an LLM with an undescribed human review; vendor authors who sell agent memory; the count is unverified beyond two records read
- sources/repos/dial481__locomo-audit.md: repo study: 99 of 1,540 questions (6.4%), so a perfect system tops out near 93.6%; audit by a model with human review, adversarial category excluded
- sources/repos/basicmachines-co__basic-memory.md: cites the same LoCoMo audit secondhand as 156 answer-key errors in 1,540 usable questions, all errors rather than only score-corrupting ones; not re-measured

## History
- 2026-11-16 b20: created from the LoCoMo audit post
- 2026-11-17 f-b116: Sources line from the Basic Memory repo, which cites the same audit (verifier b116); statement unchanged
- 2026-11-17 b121: Sources line from the locomo-audit repo study
- 2026-11-17 m-b119: merge repair: the union merge split History in two with the f-b116 Basic Memory Sources line inside it; Sources line moved back and the History blocks joined, no line dropped; statement unchanged
- 2026-11-19 b169: also attached to measure-labeller-agreement (consolidation), kept on check-the-scoring-instrument: an audit found 99 score-corrupting errors in the gold answers, ground-truth labels that are noisy
