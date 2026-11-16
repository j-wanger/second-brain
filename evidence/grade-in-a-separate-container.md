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

## History
- 2026-11-16 b8: created from Harbor
