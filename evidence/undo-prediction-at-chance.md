---
name: No yes/no question predicted which edits would be undone
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Predicting whether an agent's edit would be undone within 10 tool calls scored AUC 0.48 to 0.60 for every yes/no question tried and for size, tool and file-type baselines alike.

## Sources
- notes/items/gh-acoyfellow-write-judge.md: receipts/eval.json over 659 local sessions; not shipped
- sources/repos/acoyfellow__write-judge.md: a second write-judge study; dev n=300, and the holdout scored AUC 0.505

## History
- 2026-11-16 b66: created from write-judge; the matched simple baselines did as well, as the idea requires checking
- 2026-11-17 f-b66: dropped (verifier b66, log 10287): an edit-level rework predictor at chance against simple baselines is not a run-success monitor judged within a task; no idea claims predicting rework from a judge
- 2026-11-17 f-fix-b67: restored and attached to the new idea edit-rework-unpredictable (verifier fix-b67, log 11001): a measured result with a 'no idea covers' store_gap is new, not a drop; statement unchanged
- 2026-11-17 b110: Sources line from the write-judge repo study
