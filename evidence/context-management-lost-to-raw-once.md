---
name: On one model setup, both masking and summaries lost to raw history
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
  - {to: learn-the-context-policy, as: evidence+}
---
With one thinking model on SWE-bench Verified, masking old tool output scored 36.4% and model summaries 31.4%, both below keeping the raw history (40.4%), so trimming context was not free in every setup.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: Table 1, Gemini 2.5 Flash with thinking
- sources/repos/JetBrains-Research__the-complexity-trap.md: paired bootstrap against raw on 500 instances, Gemini 2.5 Flash (Thinking): summary -0.09 (p 0.0), masking -0.04 (p 0.0406); single runs; the README's no-degradation claim does not hold for this model

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-17 b96: Sources line from the complexity-trap repo's paired differences
