---
name: Read calls, not edits, grew with size and tracked failure, weakly
kind: finding
attached_to:
  - {to: understanding-not-editing-limits-agents, as: evidence+}
---
Read and Analyze calls grew with task size, while Edit calls grew only with more instructions. On SWE-bench Verified traces, Read plus Analyze counts correlated with failure more than lines edited, but every correlation was weak (about -0.2).

## Sources
- notes/items/arxiv-org-abs-2610-10610.md: CABRA sections 4 and 5, tool calls labelled by a small model
- notes/items/arxiv-org-abs-2610-10610.md: CABRA's SWE-bench Verified trace analysis; the note warns against reading it as strong evidence

## History
- 2026-11-16 b63: created from CABRA
