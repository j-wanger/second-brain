---
name: Real agents' additive same-file edits merged cleanly without coordination
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence-}
---
In a pilot where two real coding agents edited one shared file, they made additive edits that git merged cleanly, so the uncoordinated baseline already scored 1.00; agents also kept to planner-assigned scopes (leakage 0.00, K = 5).

## Sources
- sources/repos/sumanyumuku98__Nerveplane.md: results.md; frontier Claude Code only, one shared-file scenario; scripted edits that rewrite the same lines do conflict

## History
- 2026-11-18 b158: created from the Nerveplane repo study
