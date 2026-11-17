---
name: A rerun tool exited 0 after a subtest aborted its siblings
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
When a subtest called FailNow on its parent and stopped its siblings, a test-rerun tool reran only the failures it saw and exited 0 while reporting 3 failures; its incomplete-run guard missed the signal.

## Sources
- notes/items/gh-gotestyourself-gotestsum.md: issue #565 (2026-04)

## History
- 2026-11-16 b45: created from the gotestsum study
