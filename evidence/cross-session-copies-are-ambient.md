---
name: Messages copied from the agent's other sessions are ambient context only
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Render messages copied in from the same agent's other sessions as marked context blocks that never route replies, never count as commands, so a copied /clear is inert, and never trigger a turn on their own.

## Sources
- sources/repos/nanocoai__nanoclaw.md: formatter.ts and cross-session-echo.test.ts; the properties are pinned by tests; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
