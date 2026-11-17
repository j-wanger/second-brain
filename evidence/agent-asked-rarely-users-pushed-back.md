---
name: "An agent stopped to ask in about 3% of turns while users pushed back often"
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
In real sessions one coding agent stopped to ask in 3.0-3.2% of turns, while users interrupted in 3.5-5.2% and pushed back in about 46%.

## Sources
- notes/items/arxiv-org-abs-2604-20779.md: one agent; counts only the dedicated question tool, so plain-text questions may be uncounted (inferred by the note)
- conflicts with: agent-self-stops-outnumber-interrupts

## History
- 2026-11-16 b42: created from SWE-chat
- 2026-11-17 b76: conflicts-with line added for agent-self-stops-outnumber-interrupts; statement unchanged
