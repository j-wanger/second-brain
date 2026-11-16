---
name: Run null, random and tampering agents through the grader
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run null, random and state-tampering agents through the grader; any score above the floor is a grader bug. Isolate the agent from the evaluator, keep gold data out of reach, and count crashed tasks as zero.

## Sources
- notes/items/epoch-ai-benchmarks-swe-bench-verified-review.md: RDI's trustworthy-benchmark checklist, cited by the review
- notes/items/neurips-cc-virtual-2026-172887.md: a do-nothing agent must score zero, or some constraints pass on the untouched starting state; abstract only

## History
- 2026-11-16 b20: created from Epoch AI's SWE-bench Verified review
- 2026-11-16 b24: gained a Sources line from Red-Teaming the Grader
- notes/items/arxiv-org-abs-2507-02825.md: ABC III.13 asks to report trivial agents, such as one that does nothing

## History
- 2026-11-16 b20: created from Epoch AI's SWE-bench Verified review
- 2026-11-16 b26: Sources line from the ABC checklist paper; statement unchanged
