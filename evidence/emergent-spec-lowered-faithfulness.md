---
name: A spec disclosed over many requests lowered final faithfulness
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Disclosing a spec over about 60 requests instead of one prompt lowered final faithfulness: one-shot won 16/20 papers on Claude Code and 14/20 on Codex, reuse of earlier modules roughly halved, and semantic loss appeared only on Claude Code.

## Sources
- notes/items/arxiv-org-abs-2603-17104.md: SLUMP, 20 ML papers with synthetic request scripts; Wilcoxon p=0.0003 and p=0.012; seed count not found, likely one run per paper per condition

## History
- 2026-11-16 b51: created from SLUMP
