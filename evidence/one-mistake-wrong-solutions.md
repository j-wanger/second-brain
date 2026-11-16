---
name: Wrong solutions with one realistic mistake each must fail
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
For each task, write a plausible but wrong solution with one realistic mistake, and require the verifier to fail every one of them.

## Sources
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: baselines/naive/*.sh, one per task; unmeasured
- notes/items/gh-eth-sri-testsuitebench.md: mutants.py: each mutant violates one assigned spec rule as narrowly as possible, in logic a re-implementer could get wrong, never by detecting test names or post-processing a right answer

## History
- 2026-11-16 b22: created from lgtm-agent-eval-harness
- 2026-11-16 b27: Sources line from TestSuiteBench
