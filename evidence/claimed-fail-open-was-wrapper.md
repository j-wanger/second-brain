---
name: A reported fail-open exit did not reproduce; a masking wrapper was the likely cause
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A claim that a secret scanner exited 0 on a config-load failure did not reproduce: across builds and six log levels every such failure exited 1; the leading explanation is a wrapper masking the code, such as tee without pipefail.

## Sources
- notes/items/gh-betterleaks-betterleaks-issues-383.md: a commenter's runs; the cause is inferred and the reporter has not answered

## History
- 2026-11-16 b44: created from betterleaks issue 383; the layer around the check, not the check, is the likely silent failure
