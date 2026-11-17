---
name: A host's ephemeral injection was cut, then gone on later turns
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
One harness cut a 144,029-byte ephemeral hook message to a 49,152-byte prefix but kept it whole as a user message; ephemeral content was gone on later turns, and injection raised input-token increments from about 12 Ki to 40 Ki.

## Sources
- sources/repos/aerovato__operator-memory.md: Antigravity CLI injection guide, one model, two later user turns; usage evidence, not provider-wire capture; not a guarantee for every surface or payload size

## History
- 2026-11-17 b110: created from the operator-memory repo study
