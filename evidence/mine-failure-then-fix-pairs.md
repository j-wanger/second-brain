---
name: Mine sessions for a failed action and the action that fixed it
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Mine past agent sessions for a failed action followed by the action that succeeded, and write the resulting corrections into the agent's instruction file inside a marked section replaced on each run.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: wiki/learn.md and learn/writer.py; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
