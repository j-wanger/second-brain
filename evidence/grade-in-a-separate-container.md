---
name: Grade in a fresh container from declared artifacts
aliases: [separate verifier, copy-out manifest, tests uploaded after the agent stops]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Upload the grading tests only after the agent stops. Grade in a fresh container that receives only declared artifacts copied out of the agent's, logged in a manifest of every collection attempt, refusing overlapping claims and symlink-traversing paths.

## Sources
- notes/items/gh-harbor-framework-harbor.md: Harbor's separate verifier mode, artifact handler with manifest.json, and path-safety checks; shared mode, grading in the agent's container, is the default
- notes/items/arxiv-org-abs-2511-18397.md: proposed against runner patching: copy only declared source files out of the build container into a fresh grading image that owns its own runner config (unmeasured)

## History
- 2026-11-16 b8: created from Harbor
- 2026-11-16 b16: Sources line from the reward-hacking generalization paper; statement unchanged
