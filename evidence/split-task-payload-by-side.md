---
name: Split each task record into an agent side and a grader side
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Build two views of each task in code: the agent side gets only the ID, repo, base commit and task text; the behaviour tests, reference fix, issue and PR exist only on the grading side.

## Sources
- notes/items/gh-zlab-princeton-sweeper-bench.md: SWEeper-Bench src/data.py pred_row() and eval_row()

## History
- 2026-11-16 b24: created from SWEeper-Bench
- 2026-11-16 b30: Sources line from Agent Retrieval Bench; statement unchanged
- 2026-11-16 f-b30: arxiv-org-abs-2607-24882 Sources line removed (verifier b30, log 3846): base-commit freezing is the same topic, not the agent-and-grading split the statement describes; moved to bound-eval-sandbox-by-information
