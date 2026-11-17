---
name: Gate a test rerun on a complete, small failure set
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Before rerunning failed tests, report red with no rerun on build errors, an exit code above 1, a suspected panic (some tests never ran) or more leaf failures than a cap (default 10); recheck after every rerun.

## Sources
- notes/items/gh-gotestyourself-gotestsum.md: cmd/main.go and cmd/rerunfails.go; the code gives no reason for 10

## History
- 2026-11-16 b45: created from the gotestsum study
