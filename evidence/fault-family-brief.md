---
name: Give the generator a short brief per fault family
kind: technique
attached_to:
  - {to: brief-generators-by-fault-family, as: technique}
---
Write a short brief for a test or input generator: for each fault family, why it survives the current checks and what input kills it, plus the hard rule that the correct implementation must still pass.

## Sources
- notes/items/arxiv-org-abs-2609-22220.md: WITNESS_BRIEF.md and the ladder briefs

## History
- 2026-11-16 b56: created from the KernelBench checker study
