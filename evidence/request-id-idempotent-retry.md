---
name: "Make sandbox calls retry-safe with a request ID"
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Give each remote sandbox call a request ID; the server caches the last response so a retried request returns it instead of running again, and the client backs off exponentially with jitter.

## Sources
- notes/items/gh-swe-agent-swe-rex.md: remote.py and server.py; the source says idempotency is not guaranteed with concurrent clients

## History
- 2026-11-17 b69: created from SWE-ReX
