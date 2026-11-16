---
name: Gate retry feedback so it cannot carry the answer
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
The retry message carries the agent's own output plus a sanitized fail signal, and a leak gate refuses any message holding golden values or resolution phrases.

## Sources
- notes/items/gh-veriker-admit-only-what-rederives.md: extract_fail_signal and assert_no_leak in the experiment code; read, not run

## History
- 2026-11-16 b15: created from veriker admit-only-what-rederives
