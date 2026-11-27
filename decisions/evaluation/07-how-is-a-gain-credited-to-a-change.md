---
id: evaluation/7
theme: evaluation
question: How is a gain credited to a change?
principle: Credit a gain to a change only against a control that differs in that change alone, including budget and run setup, and report cost beside accuracy.
check: 'For each claimed gain, inspect its comparison. PASS: it shows a baseline arm and one arm per ingredient, all from one recorded snapshot with equal budget, with cost per task (time, calls, tokens or money) beside accuracy; each live claim compares matched windows or a fixed cohort with a noise replay and a drift check recorded. PARTIAL: a like-for-like comparison with cost exists but no per-ingredient ladder, or live windows are matched without a drift check. GAP: a gain is credited from a single before/after with different budgets or setups, or without cost.'
status: proposed
ideas:
- ablation-ladder
- fork-state-per-stage
- cost-beside-accuracy
- judge-part-changes-by-whole-run
- compare-like-windows
- replay-diff-regression-noise-or-drift
loose:
- attribute-by-run-boundary
from:
- evaluation/9
audit: passes
---
**Default:** Credit a gain to a change only against a control that differs in that change alone, including budget and run setup, and report cost beside accuracy. Offline, score a ladder (baseline, then each ingredient alone) with every arm forked from one verified snapshot under one fixed judge (see [decision: "How do we know the reference answers, scoring tools and run records are trustworthy?"]). Judge a change to one part by the whole run's time, calls and cost. Live, count a change only across comparable before and after windows or a fixed cohort, after ruling out rerun noise and outside drift.
**Why:** Part of a named gain often comes from a better prompt or more compute: in one defence, removing only a prompt addendum returned evals to about base rates. A higher score may come only from more calls, and cost can differ far more than accuracy.
**Changes when:** Ingredients feed one another: also run joint removals, since cuts made together broke a relay that one-at-a-time ablation missed.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-27: citation text of evaluation/5 updated to its renamed question ("How do we know the reference answers, scoring tools and run records are trustworthy?"); policy, check, frontmatter and audit unchanged.
