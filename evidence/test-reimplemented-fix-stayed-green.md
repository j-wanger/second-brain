---
name: A test that reimplemented the fix stayed green while the shipped script was broken
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
---
Functional testing on a real Windows machine found 2 of 6 recovery mechanisms silently broken while the test suite stayed green, because a test reimplemented the fix instead of running the shipped script.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: docs/evals.md; single Windows machine, fixed in v3.2.0

## History
- 2026-11-17 b101: created from the planning-with-files repo study
