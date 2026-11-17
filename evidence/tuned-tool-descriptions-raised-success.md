---
name: Tuning tool descriptions with the prompt raised call success
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
With 1000 tools, o3-mini call success rose from 51.3 (base) to 58.7 (prompt-only optimization) to 64.5 when tool descriptions were optimized too; 55 of 500 descriptions were edited, growing 16% on average.

## Sources
- notes/items/arxiv-org-abs-2604-19821.md: JTPRO on ToolACE; averages over 5-10 runs with no variance or significance tests; a private set gave 46.5, 54.3, 66.8

## History
- 2026-11-17 b70: created from JTPRO
