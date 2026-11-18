---
name: An installed but unmentioned memory server was almost never called
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
An MCP memory server installed but never mentioned in the prompt was called in 4 of 799 scored trials (0.5%), with no detectable pass change; when told, the same harnesses used it in 76% to 96% of trials.

## Sources
- sources/repos/garrytan__g-harness-evals.md: findings/2026-11-01-untold; dev, not confirmatory, two smaller Claude models only

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
