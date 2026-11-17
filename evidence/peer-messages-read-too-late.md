---
name: Agents read few peer messages before acting
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
Agents given a message channel read only 21-23% of messages before the recipient's first edit; six open-weight configurations showed the same pattern.

## Sources
- notes/items/arxiv-org-abs-2611-00314.md: ParallACT channel scenarios; send-msg and recv-msg scripts the agent must call

## History
- 2026-11-16 b52: created from ParallACT
