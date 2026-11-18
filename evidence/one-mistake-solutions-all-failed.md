---
name: Every one-mistake wrong solution failed its task's verifier
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On 5 bundled coding tasks, the reference solution passed 3/3 trials on each (pass@1 1.00), while a wrong solution with one realistic mistake and a no-op each scored 0/1 on every task.

## Sources
- sources/repos/mishraashmit0025-lgtm__Agent-Eval-Harness.md: README results table; one wrong solution per task, one trial each; no valid alternative solutions or real agents run

## History
- 2026-11-18 b142: created from the Agent-Eval-Harness repo study
