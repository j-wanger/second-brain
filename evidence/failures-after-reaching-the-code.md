---
name: Most strong-model failures reached the right code and botched the edit
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
60-69% of capable-model failures on two agent scaffolds edited the right functions and still produced a wrong patch; strong models mostly failed after reaching the code, not at finding it.

## Sources
- notes/items/arxiv-org-abs-2603-24631.md: Section 4.1, Table 1; 53-72% at other recall thresholds; read precision was only 0.04-0.06, agents opening 8-12 more files than needed (A.2); code repo expired, unread

## History
- 2026-11-16 b54: created from TRAJEVAL
