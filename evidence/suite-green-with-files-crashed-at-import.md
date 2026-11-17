---
name: A green suite count hid test files that crashed at import
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one model-built repository, a baseline suite reported 2,467 passes while 8 test files crashed at import and ran zero cases.

## Sources
- notes/items/gh-xpropel-pi-remote.md: the project's own refactor log

## History
- 2026-11-17 b85: created from Pi-Remote
