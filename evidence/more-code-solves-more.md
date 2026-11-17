---
name: Models that write more code also solve more tasks
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence-}
---
Across benchmark boards with 26 or more models, models whose fixes add more code also solve more tasks (Spearman 0.33 to 0.60), so a smaller footprint is not always better.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony README, from published patches; correlation only
- sources/repos/La5u__Parsimony.md: README, measured 2026-10-13; the same-task ratio removes the small-task part but not a model's tendency to write less

## History
- 2026-11-16 b15: created from Parsimony
- 2026-11-17 b97: Sources line from the Parsimony repo study
