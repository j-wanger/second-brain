---
name: A green suite count hid test files that crashed at import
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one repository the note judges model-built (inferred), a baseline suite reported 2,467 passes while 8 test files crashed at import and ran zero cases.

## Sources
- notes/items/gh-xpropel-pi-remote.md: the project's own refactor log

## History
- 2026-11-17 b85: created from Pi-Remote
- 2026-11-17 f-b85: the source's hedge restored (verifier b85, log 12882): the note only infers the repository is model-built
