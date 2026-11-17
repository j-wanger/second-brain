---
name: Long-context failures came after retrieval and ended in success claims
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
Under long context, a coding agent's failures came after it had the requirements: they never became active tasks, edits drifted, contradicting tool output went unheeded, and 38 of 44 failed rows ended with a success claim.

## Sources
- notes/items/arxiv-org-abs-2607-17937.md: sec. 5.4; stage labels hand-coded by a single coder

## History
- 2026-11-16 b59: created from the context-rot white-box study
