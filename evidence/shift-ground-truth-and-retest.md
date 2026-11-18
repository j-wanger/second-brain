---
name: "Change the ground truth, then retest"
kind: technique
attached_to:
  - {to: evaluate-memory-over-time, as: technique}
aliases: [four-phase protocol, staleness test]
---
To learn whether stored context goes stale and hurts, learn, test with memory frozen, then change the ground truth, learn again and retest. One scored run cannot show this.

## Sources
- notes/items/arxiv-org-abs-2602-16173.md: PAHF swaps each persona for an evolved version between learning phases
- sources/repos/facebookresearch__PAHF.md: phases 2 and 4 disable both feedback channels; phase 3 loads evolved personas; learning speed scored by average cumulative personalization error

## History
- 2026-11-15 b2: created from PAHF, partial overlap with planted-ground-truth
- 2026-11-15 b2: overlap added to stale-use-probe
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to evaluate-memory-over-time (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-17 b125: Sources line added from the PAHF repo study
