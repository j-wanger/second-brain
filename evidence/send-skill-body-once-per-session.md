---
name: Send a skill body once per provider session, then a pointer
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Since the provider replays history, send a matched skill body in full once per provider session and a one-line pointer afterwards; reset the record on compaction and roll it back if the turn never reached the provider.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: delivery_records.py, keyed by body hash (unmeasured)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
