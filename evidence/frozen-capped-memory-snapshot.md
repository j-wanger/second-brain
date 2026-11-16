---
name: Inject capped memory as a frozen snapshot at session start
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap the always-loaded memory files (2,200 and 1,375 characters) and inject them as a frozen snapshot at session start; writes during the session go to disk only and appear next session.

## Sources
- notes/items/gh-nousresearch-hermes-agent.md: Hermes Agent memory tool (unmeasured)

## History
- 2026-11-16 b31: created from Hermes Agent
