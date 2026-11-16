---
name: Restating constraints and per-turn model warnings barely helped
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
Restatement checkpoints left violations nearly unchanged (Gemini Pro 25.0 to 25.0, Llama 93.4 to 92.1), and a per-turn model monitor that injected warnings naming flagged constraints helped one model of four.

## Sources
- notes/items/arxiv-org-abs-2604-28031.md: DriftBench, ideation tasks; the monitor warns but cannot send work back
- conflicts with: one-restatement-helps-more-do-not

## History
- 2026-11-16 b12: created from DriftBench
- 2026-11-16 b12: conflicts-with line added (instruction-survival compaction study)
