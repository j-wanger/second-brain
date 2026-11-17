---
name: A prompt-and-tool-description optimizer beat prompt-only optimization
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
With 1000 tools, o3-mini call success rose from 51.3 (base) to 58.7 (GEPA) to 64.5 (JTPRO), which also optimizes tool descriptions but differs from GEPA in several parts at once; no ablation isolating the descriptions was found.

## Sources
- notes/items/arxiv-org-abs-2604-19821.md: JTPRO on ToolACE; averages over 5-10 runs with no variance or significance tests; a private set gave 46.5, 54.3, 66.8; 55 of 500 descriptions were edited, growing 16% on average

## History
- 2026-11-17 b70: created from JTPRO
- 2026-11-17 f-b70: statement and name reworded (verifier b70, log 10825): JTPRO changes typed failure classes, merge-with-best and slot globalization beside the descriptions, and no ablation was found, so the gain is not credited to descriptions
