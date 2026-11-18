---
name: Plant a fault to run the recovery path
aliases: [planted bug, exercise the fix loop]
kind: pattern
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
A capable agent usually passes on its first try, so its verify-and-fix path rarely runs. To test that path, plant a plausible fault the agent will not notice while working but the check will catch.

## Implementations
- sources/repos/cyrusagents__cyrus.md: a test drive plants a pre-existing bug in code the feature does not touch, so verification fails and the fixer and retry run

## History
- 2026-11-17 b121: created from the Cyrus repo study
