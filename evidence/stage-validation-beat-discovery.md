---
name: Per-stage validation helped more than per-stage discovery, by small margins
kind: finding
attached_to:
  - {to: freeze-accepted-stages, as: evidence+}
---
Stage hooks raised a 1-5 judge score for spec-driven feature work from 3.51 to 3.66 (p < 0.05); discovery alone gave 3.53 and validation alone 3.57. Blind human votes favoured the hooks 33 to 19, with 8 ties.

## Sources
- notes/items/arxiv-org-abs-2604-05278.md: Spec Kit Agents; one generator, 32 features, LLM judge, no repeated seeds; human votes over 6 tasks; SWE-bench Lite 56.5% to 58.2%, no variance

## History
- 2026-11-17 b72: created from Spec Kit Agents
