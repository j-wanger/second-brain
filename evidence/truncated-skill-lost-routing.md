---
name: A truncated skill body lost its routing steps
kind: finding
attached_to:
  - {to: skill-body-byte-ratchet, as: evidence+}
---
Forced onto a host path that truncates skill bodies, a 28,520-byte body was cut at 8,000 bytes inside its routing section, so its steps 1-10 were never injected.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: one skill on one host path, not the shipping path; the authors say a cap that does not bite today is no argument that a body over it is fine

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to skill-body-byte-ratchet (consolidation): host truncation cut the routing section, supporting the byte cap
