---
name: Rebuild a crashed session's state at the next start
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
If a session never ended, the next session start renders a read-only snapshot from its last 64 recorded observations, capped at 6,000 characters, so work continues without an end-of-session write.

## Sources
- notes/items/gh-akitaonrails-ai-memory.md: ai-memory crash recovery, built from hook-captured events (unmeasured)

## History
- 2026-11-16 b31: created from ai-memory
