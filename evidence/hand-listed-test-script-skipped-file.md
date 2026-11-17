---
name: A hand-listed test script left a test file unrun
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A test script that lists its test files by hand omitted one test file, so that file never ran; the omission was found by diff.

## Sources
- notes/items/gh-xpropel-pi-remote.md: npm test omits one test file (checked by diff)

## History
- 2026-11-17 b85: created from Pi-Remote
