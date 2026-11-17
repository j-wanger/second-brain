---
name: A record validator checked every stated version against the newest model
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Read from code: a trajectory validator accepts version labels v1.0 through v1.8 but checks every file against the v1.8 model, so a file labelled v1.0 that uses v1.8 fields still passes; valid does not mean it matches its stated version.

## Sources
- notes/items/harborframework-com-docs-trajectory-format.md: trajectory_validator.py has no branch on the version; inferred from the code, not run

## History
- 2026-11-17 b78: created from Harbor's ATIF
