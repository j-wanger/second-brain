---
name: Compute which changes need a human from the paths they touch
kind: technique
attached_to:
  - {to: review-only-the-anomalies, as: technique}
---
Decide that a pull request needs a human decision from the paths it touches (agent rules, agent config, CI, dependencies), never from the agent's own declaration; sample other merges for human review, 0.4 if user-visible and 0.15 if internal.

## Sources
- sources/repos/CapeOfGoodCode__prepush-ci.md: .github/request-kinds.json and docs/agentic-engineering.md

## History
- 2026-11-17 b90: created from the prepush-ci repo
