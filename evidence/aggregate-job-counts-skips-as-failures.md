---
name: One required CI job fails if any needed job was skipped or cancelled
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Make one aggregator job the required check; it fails when any job it needs was skipped, cancelled or failed. Limit cancel-in-progress to pull requests, and let no trigger cancel a running check.

## Sources
- notes/items/gh-capeofgoodcode-prepush-ci.md: the repo's own ci.yml; description edits do not trigger CI; read, not run
- notes/items/gh-k9i-0-ccpocket.md: a fan-in job with if: always() asserts each upstream result equals success, giving one required check; a shard with zero files fails
- notes/items/gh-zed-industries-zed-pull-26551.md: GitHub counted a skipped required aggregate check as passing; Zed's fix ran it with if: always() and a step naming each expected job that did not succeed

## History
- 2026-11-16 b36: created from prepush-ci
- 2026-11-16 b45: Sources line from the CC Pocket study
- 2026-11-16 b64: Sources line from the Zed CI refactor study
