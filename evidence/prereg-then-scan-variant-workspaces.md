---
name: Freeze an eval by hash, then scan each variant workspace for leaks
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Preregister cases, variant commands and oracle fingerprints by hash and refuse to run if any changed. Before any variant starts, build and scan every variant's workspace for oracle copies, original history or grader paths, refusing on a find.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: docs/eval.md; the stated threat model is honest-author mistakes, the scan checks only listed channels and literal paths, and it is not a sandbox (unmeasured)

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
