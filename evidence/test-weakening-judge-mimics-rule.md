---
name: A model judge of test weakening scored well against labels from a code rule
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A yes/no model judge of test-weakening edits scored holdout AUC 0.936, precision 82% and recall 93% at 0.5, but its labels came from a code rule (assertions removed or skip added), never run as the guard itself.

## Sources
- notes/items/gh-acoyfellow-write-judge.md: receipts/eval.json, holdout n=58 split by session; the note infers the rule is the ceiling the model approximates
- sources/repos/acoyfellow__write-judge.md: a second write-judge study; same receipt, dev n=66 at AUC 0.924; one author's sessions, one judge model

## History
- 2026-11-16 b66: created from write-judge
- 2026-11-17 b110: Sources line from the write-judge repo study
