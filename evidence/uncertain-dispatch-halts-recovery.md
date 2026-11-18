---
name: A dispatched call without a result halts recovery
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Journal each model or worker request before dispatch and replay committed results on resume; a call dispatched without a settled result is uncertain, so recovery halts instead of re-sending it, and its budget reservation is kept.

## Sources
- sources/repos/proteus-evolve__Proteus.md: proteus/core/recovery.py and ledger.py; a local ledger, not an exactly-once executor; unmeasured

## History
- 2026-11-18 b150: created from the Proteus repo study
