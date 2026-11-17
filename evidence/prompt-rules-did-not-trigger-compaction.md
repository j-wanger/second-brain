---
name: Prompt rules did not make a model compact its context
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Given a compact() action and compaction rules in its prompt, a base coding model rarely called it; a rubric-only prompt method gained 1.3 points.

## Sources
- notes/items/arxiv-org-abs-2610-02163.md: Section 2.2 and Table 1; one model (Qwen3-Coder-30B-A3B)

## History
- 2026-11-16 b65: created from the AutoCompact paper
