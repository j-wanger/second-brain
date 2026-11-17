---
name: Fit a JSON tool result to a cap by dropping list tails with counts
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Cap every tool result at a fixed JSON size: drop items from the end of the largest list, adding a more_<key> count and a truncated flag, then shorten long strings in steps.

## Sources
- sources/repos/PramodBasavarajMenasi__siftwise.md: src/siftwise/mcp/server.py _fit, an 8000-character cap with strings cut to 200, 80 and 30 characters

## History
- 2026-11-17 b102: created from the siftwise repo study
