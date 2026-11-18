---
name: A marker-delimited block in the context file points at the current plan
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Keep a marker-delimited managed block inside the agent's context file that points at the latest plan, refreshed by hooks after the spec and plan steps; text outside the markers is never touched.

## Sources
- sources/repos/github__spec-kit.md: extensions/agent-context README and update command; opt-in, read, not run

## History
- 2026-11-17 b128: created from the Spec Kit repo study
