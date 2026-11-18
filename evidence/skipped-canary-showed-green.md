---
name: A budget-skipped release check stayed green for eleven releases
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
A canary check skipped for budget sat untested for eleven harness releases while it still showed green; the fix was a free floor of checks and an untested state that never displays as green.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: docs/user-guide.md; one incident, reported by the authors

## History
- 2026-11-17 b133: created from the config-drift-checker repo study
