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
- sources/repos/kodustech__kodus-ai.md: multi-round review evals inject sandbox faults (dead, dies mid-verify, one file unreadable, flaky then back) to check that findings whose premise was never read are not shipped (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
- 2026-11-18 b136: refined with the kodus-ai repo study; statement unchanged
