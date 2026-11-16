---
name: Regrade a recorded run without rerunning the agent
aliases: [regrade from the record]
kind: technique
attached_to:
  - {to: fork-state-per-stage, as: technique}
---
Store each run's copied-out artifacts, then score it again with a new verifier without rerunning the agent. Allow it only if the new verifier's declared inputs appear in the recorded manifest, and never modify the record.

## Sources
- notes/items/gh-harbor-framework-harbor.md: Harbor's regrade command runs a new separate verifier against a recorded trial

## History
- 2026-11-16 b8: created from Harbor
