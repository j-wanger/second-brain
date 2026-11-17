---
name: Over a cap, fall back to shorter renderings and ask for a narrower query
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Give every read tool a character cap; over it, fall back to shorter renderings (locations only, then per-file counts, then a summary) and tell the agent to narrow the query rather than raise the cap.

## Sources
- notes/items/gh-oraios-serena.md: _limit_length in tools_base.py (unmeasured)

## History
- 2026-11-16 b53: created from Serena
