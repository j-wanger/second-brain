---
name: Build repair hints only from the run's own check findings
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
After rollback, build the retry hint only from the run's own check findings, with no parameter letting ground truth, the failure label or later tool results reach the prompt; name the failing check without values; fix the retry budget beforehand.

## Sources
- sources/repos/sunnydubey1111__agent-trajectory-sentinel.md: derail/intervene/rollback.py and repair_policy.py; max_attempts is 2 (unmeasured as a design choice)

## History
- 2026-11-18 b158: created from the agent-trajectory-sentinel repo study
