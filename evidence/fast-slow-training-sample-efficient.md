---
name: On reasoning tasks, interleaving prompt optimization with RL was up to 3x more sample-efficient than RL alone
kind: finding
attached_to:
  - {to: optimize-scaffold-and-weights-together, as: evidence+}
---
On reasoning tasks, Fast-Slow Training (prompt optimization interleaved with RL) was up to 3x more sample-efficient than RL alone, stayed nearer the base model (up to 70% less KL), and kept acquiring new tasks under domain shift where RL stalled.

## Sources
- sources/web/arxiv-2605-12484.md: Tiwari et al.; 'up to' figures from the abstract; reasoning tasks, not multi-step agent tasks; the prompt-only arm is reported qualitatively, the authors stating that in-context learning cannot by itself typically match the gains of updating parameters

## History
- 2026-11-24 b183: created; evidence+ on optimize-scaffold-and-weights-together
