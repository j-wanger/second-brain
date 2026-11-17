---
name: Repair success fell to zero as linked corruptions were added
kind: finding
attached_to:
  - {to: understanding-not-editing-limits-agents, as: evidence+}
---
On 930 corrupted-function repair tasks over 30 repositories, agent success ran from about 55% on the easiest to 0% on the hardest; with 4 linked functions corrupted at once, o4-mini fell to 0%.

## Sources
- notes/items/arxiv-org-abs-2506-00172.md: Breakpoint Sec. 4; budget 16 tool calls and 4 submissions

## History
- 2026-11-16 b70: created from Breakpoint
