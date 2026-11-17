---
name: Expose measuring tools only once the work passes
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Gate an agent's tools by state: it cannot run the measuring tool until its suite passes, and each edit is checked for cheating before it is written.

## Sources
- notes/items/arxiv-org-abs-2610-14808.md: Sect. 3.3 Revise, Validate and Assess tools; no ablation, benefit unmeasured

## History
- 2026-11-16 b56: created from Testuary
