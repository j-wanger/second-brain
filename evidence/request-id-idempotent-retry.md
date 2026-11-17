---
name: "Make sandbox calls retry-safe with a request ID"
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Give each remote sandbox call a request ID; the server caches the last response so a retried request returns it instead of running again, and the client backs off exponentially with jitter.

## Sources
- notes/items/gh-swe-agent-swe-rex.md: remote.py and server.py; the source says idempotency is not guaranteed with concurrent clients
- sources/repos/SWE-agent__SWE-ReX.md: remote.py backoff from 0.1 s, doubled plus jitter, capped at 5 s; server.py replays the last response

## History
- 2026-11-17 b69: created from SWE-ReX
- 2026-11-17 b104: Sources line from the SWE-ReX repo study
