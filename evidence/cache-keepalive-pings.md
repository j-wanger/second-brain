---
name: Keepalive pings stop the prompt cache expiring between turns
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Between user turns, re-send the cacheable prompt prefix just under every 5 minutes, for a set number of pings, so the provider's prompt cache does not expire while the user is idle.

## Sources
- sources/repos/Aider-AI__aider.md: base_coder.py; the delay is 5*60-5 seconds and the number of pings is configured; unmeasured

## History
- 2026-11-17 b87: created from the aider repo note
