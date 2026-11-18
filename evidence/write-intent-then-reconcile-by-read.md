---
name: Record a write intent, then reconcile by reading
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Before a remote memory write, append a pending intent with a content digest; after success, append a receipt. On restart, reconcile each pending intent by reading the remote content, never by resubmitting.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: integrations/tau continuity.py and DESIGN.md; an unconfirmed write refuses automatic retry (unmeasured)

## History
- 2026-11-17 b116: created from the Basic Memory repo note
