---
name: Distilled lessons and skills scored below no memory on a coding benchmark
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence-}
  - {to: raw-value-summary-key, as: evidence+}
---
On BigCodeBench-Hard with a 4B model, pass@1 was 16.9 with no memory, 21.6 with retrieval of raw past trajectories, 20.3 for one memory system, and 14.9 and 11.5 for distilled lessons and skills.

## Sources
- notes/items/arxiv-org-abs-2610-34073.md: Sec. 5.1, Appendix C.6.1; one benchmark, one small model, single-shot generation
- conflicts with: distilled-lessons-beat-raw-trajectories

## History
- 2026-11-16 b40: created from Memory Tax
- 2026-11-16 b50: conflicts-with line added for distilled-lessons-beat-raw-trajectories (ReasoningBank); statement unchanged
