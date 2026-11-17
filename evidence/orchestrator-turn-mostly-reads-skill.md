---
name: An orchestrator turn spent most of its tokens reading its skill
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In one orchestrator's scenario rehearsal, 8 turns all passed at 156k to 199k tokens each, most of it reading a 511-line skill that held every rule.

## Sources
- notes/items/gh-mariomagdy-foreman.md: the project's own rehearsal record, 8 turns
- sources/repos/MarioMagdy__foreman.md: repo study; the init rehearsal put a turn at about 165k tokens (160k and 169k, both PASS) because the skill, local overlay and references are read before any decision; one run per case, tiny repo

## History
- 2026-11-16 b46: created from foreman
- 2026-11-17 b99: Sources line from the foreman repo study
