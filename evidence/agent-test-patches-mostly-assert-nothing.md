---
name: Most agent-written test patches asserted nothing
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Of 86,156 test patches in agent-authored pull requests, 80.2% had weak oracles and 78.9% no assertion pattern at all; strong oracles appeared in 18.2% of feature-task patches against 24.9% for test-focused tasks.

## Sources
- notes/items/arxiv-org-abs-2606-18168.md: All Smoke, No Alarm; regex classifier with gaps on diff-only views, 2025 agents with Codex dominant, so the no-assertion rate is likely inflated

## History
- 2026-11-17 b70: created from All Smoke, No Alarm
