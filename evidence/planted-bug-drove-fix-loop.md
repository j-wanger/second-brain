---
name: A planted bug made the verify-fix loop run once
kind: finding
attached_to:
  - {to: plant-a-fault-to-run-the-recovery-path, as: evidence+}
---
In one test drive on a toy repository, a planted bug made the verify-fix loop (max 4 iterations) fail with 3 failing tests; after the fixer ran, the second iteration passed with 17 tests.

## Sources
- sources/repos/cyrusagents__cyrus.md: apps/f1/test-drives/004; a single run, the issue told the agent not to run tests while coding, and the loop was later replaced by skills

## History
- 2026-11-17 b121: created from the Cyrus repo study
