---
name: Model summaries of agent history lengthened runs
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
With model summaries replacing old turns, one model averaged 52 turns against 44 with masking; summary calls cost up to 7.2% of instance cost with little cache reuse. That summaries hid failure signals is the authors' untested guess.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: sections 4.4 and 5.2
- notes/items/gh-jetbrains-research-the-complexity-trap.md: mean run length rose about 15% under summary (section 4.4)

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-16 b53: Sources line from the Complexity Trap repo
- 2026-11-16 f-b50: moved from derived-knowledge-checkable-against-origin to cost-beside-accuracy (verifier b50, log 7451)
