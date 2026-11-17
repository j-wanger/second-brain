---
name: Most test files in one likely model-built repository read source text
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In one repository the note judges model-built (inferred), 109 of 169 test files read source text instead of running behaviour.

## Sources
- notes/items/gh-xpropel-pi-remote.md: counted over the repository's test files

## History
- 2026-11-17 b85: created from Pi-Remote
- 2026-11-17 f-b85: the source's hedge restored in statement and name (verifier b85, log 12885): the note only infers the repository is model-built
