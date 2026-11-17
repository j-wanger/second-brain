---
name: Move one cache mark to the newest message each turn
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
With an append-only history, clear every cache-control mark each turn and set a single one on the last message, so the cached prefix grows with the conversation.

## Sources
- sources/repos/SWE-agent__mini-swe-agent.md: models/utils/cache_control.py (unmeasured)

## History
- 2026-11-17 b104: created from the mini-swe-agent repo study
