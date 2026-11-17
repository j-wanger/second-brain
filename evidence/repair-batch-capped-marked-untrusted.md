---
name: Send review and CI feedback as one capped batch marked untrusted
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Gather new repair signals into one batch capped at 10 signals and 12,000 characters, listing failing check names and links rather than logs, and tell the builder to treat the content as untrusted evidence, not instructions.

## Sources
- notes/items/gh-owainlewis-machinist.md: Machinist's repair batch; read in code, unmeasured

## History
- 2026-11-16 b66: created from Machinist
