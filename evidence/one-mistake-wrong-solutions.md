---
name: Wrong solutions with one realistic mistake each must fail
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
For each task, write a plausible but wrong solution with one realistic mistake, and require the verifier to fail every one of them.

## Sources
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: baselines/naive/*.sh, one per task; unmeasured

## History
- 2026-11-16 b22: created from lgtm-agent-eval-harness
