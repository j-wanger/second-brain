---
name: No yes/no question predicted which edits would be undone
kind: finding
attached_to:
  - {to: judge-run-monitors-within-task, as: evidence+}
---
Predicting whether an agent's edit would be undone within 10 tool calls scored AUC 0.48 to 0.60 for every yes/no question tried and for size, tool and file-type baselines alike.

## Sources
- notes/items/gh-acoyfellow-write-judge.md: receipts/eval.json over 659 local sessions; not shipped

## History
- 2026-11-16 b66: created from write-judge; the matched simple baselines did as well, as the idea requires checking
