---
name: Seal every model send before dispatch and join it to accounting
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before each model call is dispatched, persist a sealed, digested record of the exact payload, and audit that every sealed record joins exactly one accounting attempt (dispatched, refused or released) and back.

## Sources
- sources/repos/razzant__ouroboros.md: docs/MODEL_SEND_OBSERVABILITY.md and ouroboros/model_send_seal.py (unmeasured)

## History
- 2026-11-18 b151: created from the Ouroboros repo study
