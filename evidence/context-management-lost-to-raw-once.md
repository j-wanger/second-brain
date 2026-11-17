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

## History
- 2026-11-16 b50: created from The Complexity Trap
