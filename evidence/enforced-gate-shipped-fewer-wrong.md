---
name: An enforced evidence gate shipped fewer wrong results than advisory review
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On 9,240 cells with injected traps, wrong results shipped: plain retry 18/1800, budget-capped retry 31/1800, advisory review 14/1800, evidence-gated loop 2/1800, at 81 s and 205k tokens per cell against 55 s and 171k.

## Sources
- notes/items/arxiv-org-abs-2607-14890.md: Sec. 5.2; one model family, 24 tasks, self-built corpus; most of the effect came from one task; real-work base rate unknown

## History
- 2026-11-16 b65: created from the Proof-or-Stop evidence-gated loop paper
