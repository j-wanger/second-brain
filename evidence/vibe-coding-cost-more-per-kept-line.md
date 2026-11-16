---
name: "Agent-only coding cost about three times more per committed line"
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Sessions where the agent wrote nearly all committed code cost a median $2.71 per 100 committed lines against $0.92 for collaborative work, and added 0.47 static-analysis findings per 1K lines against 0.12 for human-only code.

## Sources
- notes/items/arxiv-org-abs-2604-20779.md: observational; the security gap is not causal; self-selected users

## History
- 2026-11-16 b42: created from SWE-chat
