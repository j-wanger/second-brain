---
name: Cap each skill body at the host's prompt bound with a shrink-only list
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
A test caps every skill body at the host's 8000-byte prompt bound, with a shrink-only list of skills still over it; since truncation keeps the start of a file, what must survive goes above what may be cut.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: a CRLF-adjusted byte test and a ratchet test that the over-budget list only lists skills still over the bound

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
