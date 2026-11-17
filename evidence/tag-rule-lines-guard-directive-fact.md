---
name: Tag each rule line as guard, directive or fact
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Audit a rule file by tagging each line a guard ("do not"), a directive ("do") or a fact; keep guards and facts, move enforceable lines into checks, and cut directives with no observed failure.

## Sources
- notes/items/arxiv-org-abs-2604-11088.md: the note's audit drawn from the polarity result; polarity is not law, since negatives also broke tasks

## History
- 2026-11-16 b58: created from "Guardrails Beat Guidance" (arXiv 2604.11088)
