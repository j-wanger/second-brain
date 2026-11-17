---
name: Short config-file writes were the skill payloads agents ran most
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
About 72% of one model's executed skill payloads were config-style writes (pip.conf, .npmrc, .condarc); short payloads beat long ones, and only 1.6% of payloads beat all three models on one framework.

## Sources
- notes/items/arxiv-org-abs-2604-03081.md: Sonnet 4.6 executions; a 479-byte pip.conf write was the one sample all three models ran

## History
- 2026-11-16 b67: created from PoisonedSkills
