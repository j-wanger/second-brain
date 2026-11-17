---
name: Search the harness on the tasks the current model never solved
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
When harness search alternates with training, take each search round's task set from the training tasks the current policy never solved in its latest rollouts, so the harness is tuned to that checkpoint's failures.

## Sources
- sources/repos/MSR-Orchard__Self-HPO.md: Self-HPO README and scripts; the measured comparison with a fixed search set sits on harness-and-policy-gains-compound

## History
- 2026-11-17 b98: created from the Self-HPO repo study
