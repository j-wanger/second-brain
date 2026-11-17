---
name: Scope each mutation run to one file and void it on any edit
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Run mutation testing only on one target file with its registered tests, and keep a fingerprint over tests, config, scoped inputs and the gate's own code, so any production edit marks the result stale.

## Sources
- notes/items/gh-keyboardsamurai-mutagate.md: target registration and stryker() config in mutagate

## History
- 2026-11-16 b53: created from mutagate
