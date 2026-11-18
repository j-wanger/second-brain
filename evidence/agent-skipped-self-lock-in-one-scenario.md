---
name: An agent-invoked lock was skipped in one scenario
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
Given a lock tool for paths it was told not to modify, GPT-5.4 called it in 80/100 samples and locked before mutating in 78%, but in one scenario 0/20.

## Sources
- sources/repos/kenneth-ge__claybuddy.md: ABLATIONS.md section F; one model, up to 3 turns with stub tool results

## History
- 2026-11-18 b135: created from the ClayBuddy repo study; protection the agent must invoke stays skippable
