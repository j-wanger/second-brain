---
name: An agent trusted a lagging search index and denied a field existed
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
An agent denied a field existed because the code-search index lagged the working tree by 5 days; a verify-before-denying prompt rule plus an index refresh moved the task from 0.595 to 1.000 (3/3).

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/investigations/codeprobe-riad/eval_writeup.md; one task, N=3 per cell; prompt and index changed together, so their contributions cannot be separated

## History
- 2026-11-18 b155: created from the codeprobe repo study
