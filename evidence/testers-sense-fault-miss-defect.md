---
name: Web test agents flagged broken apps but rarely named the bug
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Checklist-free agents testing AI-built web apps often reached binary not_pass recall above 90, but the best matched only 42.6 of known bugs (precision 48.6): they sensed something was wrong but missed the specific defect.

## Sources
- notes/items/arxiv-org-abs-2609-00081.md: CATTest, 102 apps; an LLM matcher scored bug matches, checked against humans on two models; five repeats for one model only

## History
- 2026-11-17 b79: created from the CAT web-app testing benchmark; a pass-fail verdict on buggy apps overrates the tester
