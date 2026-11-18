---
name: A capped session-start rule block showed none of the user's rules
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
A session-start rule block capped at 37,000 characters against about 185,000 eligible let truncation pick rows by accident: with a greeting as the first message, 0 of 95 user-taught rules were shown.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-memory-injection.md; store counts from one host on one day; draft RFC

## History
- 2026-11-18 b135: created from the KiroCrew repo study; content cut to fit a cap, rather than an index, lost what mattered
