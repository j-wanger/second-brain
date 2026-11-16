---
name: After each job that makes artifacts, runs tests or deploys, confirm its output exists
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
After every CI job that makes artifacts, runs tests or deploys, add a step that confirms the output exists; run shell steps with set -e, and lint configuration that fakes success, such as allow_failure.

## Sources
- notes/items/arxiv-org-abs-2509-14347.md: Sec V advice

## History
- 2026-11-16 b41: created from the silent CI failures study
