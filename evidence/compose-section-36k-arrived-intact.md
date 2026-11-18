---
name: A 36,009-character prompt section arrived intact where hook output is capped
kind: finding
attached_to:
  - {to: injection-cap-depends-on-channel, as: evidence+}
---
In one live check, a 36,009-character session-scoped prompt section reached the model fully intact, while the same host caps hook context and plain stdout at 10,000 characters.

## Sources
- sources/repos/aerovato__operator-memory.md: one live verification; the binding targets Claude Code v2.1.287+; the 10,000-character cap is from live docs (October 2026)

## History
- 2026-11-17 f-fix-b111: created (verifier fix-b111, missed item): the observed result verifier b110 (log 15631) said needs its own finding
