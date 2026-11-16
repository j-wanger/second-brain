---
name: Steer evaluation toward tasks other variants already attempted
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Keep a shared pool of failed tasks and draw evaluations from it, so variants overlap on tasks and success and failure pairs exist for comparison.

## Sources
- notes/items/arxiv-org-abs-2608-07645.md: Mendel Godel Machine shared failed-task pool, Sec. 3.2

## History
- 2026-11-16 b26: created from the Mendel Godel Machine
