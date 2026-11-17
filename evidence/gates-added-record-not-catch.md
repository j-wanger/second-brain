---
name: Added gate nodes gave a record, not an extra catch
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
In one orchestrator's rehearsal, the old version without gate nodes caught the same regression as the new one; the gates added the record, not the catch.

## Sources
- notes/items/gh-mariomagdy-foreman.md: the project's own rehearsal record, reported as an honest negative
- sources/repos/MarioMagdy__foreman.md: repo study of the scenario rehearsal; v2.1 also caught the regression, mean tokens 168.5k vs 170.8k inside the noise; workers stubbed, two repetitions per arm

## History
- 2026-11-16 b46: created from foreman
- 2026-11-17 b99: Sources line from the foreman repo study
