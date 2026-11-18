---
name: A fake agent CLI more permissive than the real one hid a bug
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
A fake agent CLI re-read the system prompt on resume, which the real CLI does not, and two integration tests stayed green on that difference for weeks; the fix was a ledger marking each faked behaviour verified, partly or assumed.

## Sources
- sources/repos/enes-alatas__spool.md: one incident (#162); FIDELITY.md

## History
- 2026-11-17 b123: created from the spool repo study
