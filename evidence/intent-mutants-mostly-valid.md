---
status: dropped
dropped_why: "verifier b79, log 12154: mutant validity is a property of the intent-mutation technique's yield, not support for measure-checker-on-a-panel; the numbers are folded into intent-mutation's Sources"
name: Intent mutants were mostly valid and far larger than token mutants
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Of 2357 intent mutants, 91% were valid (1524 killed, 620 alive), against 27.6% of 3608 token-level mutants; intent mutants were far larger edits (1-BLEU 0.67 vs 0.03). Alive ones may be equivalent, since none were filtered.

## Sources
- notes/items/arxiv-org-abs-2607-05149.md: Section V, 29 HumanEval-x Java problems, baseline muBert only

## History
- 2026-11-17 b79: created from the intent-based mutation testing paper
- 2026-11-17 f-b79: dropped (verifier b79, log 12154: mutant validity is a property of the intent-mutation technique's yield, not support for measure-checker-on-a-panel; the numbers are folded into intent-mutation's Sources)
