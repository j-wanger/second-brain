---
name: Repair the request before every model call
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before each model call, strip malformed tool calls, drop orphan tool results, backfill missing ones and cap tool-result size, measuring pressure from provider usage when it matches the request and an estimate otherwise.

## Sources
- notes/items/gh-hkuds-nanobot.md: context_governance.py; unmeasured

## History
- 2026-11-16 b60: created from the nanobot repo study
