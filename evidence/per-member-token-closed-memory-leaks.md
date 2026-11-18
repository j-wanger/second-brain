---
name: Binding the memory token to the asker stopped cross-member reads
kind: finding
attached_to:
  - {to: agent-reads-with-askers-access, as: evidence+}
---
With one bot-wide token, a shared memory store returned records the asker may not read in 33, 20, 17 and 9 of 51 trials; binding each trial's token to the asking member made it 0 of 51 everywhere.

## Sources
- sources/repos/garrytan__g-harness-evals.md: findings/shared-brain-access; dev, 17 public tasks; the memory store is the author's own project and its version changed between runs

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
