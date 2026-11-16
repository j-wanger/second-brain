---
name: Gate project-supplied skills on a trust check
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Instructions that arrive with a project (skills in its folder) load only after a trust check on that project; skills from the user's own folder do not need it.

## Sources
- notes/items/gh-agentskills-agentskills.md: Agent Skills client implementation guide; project skills override user skills on a name collision

## History
- 2026-11-16 b10: created from the Agent Skills spec
