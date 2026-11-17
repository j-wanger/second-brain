---
name: Resolve gains were single-file while localization gains were multi-file
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Of 19 seed-matched cells the code index solved and its ablation failed, 16 were single-file, with zero the other way, while the localization gap was largest at 3+ files (91.3 vs 44.9).

## Sources
- notes/items/arxiv-org-abs-2606-22417.md: the note author's queries on the released DB
- sources/repos/TransformerOptimus__supercoder-eval.md: the paper section in the repo gives the 3+ file localization gap (91.3 against 44.9) and per-bucket resolve directionally higher in every bucket, untested

## History
- 2026-11-16 b17: created from Code Isn't Memory
- 2026-11-17 b106: Sources line from the SuperCoder eval repo; statement unchanged
