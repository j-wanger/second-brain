---
name: Exploration took about half of a coding agent's tool turns and tokens
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
In 300 GPT-5.4 Mini-SWE-Agent runs on SWE-bench Multilingual, reads and searches took 56% of tool turns and 46.5% of main-agent tokens, and the first edit came at turn 8.5 on average.

## Sources
- notes/items/arxiv-org-abs-2606-14066.md: FastContext Section 2; one model, one benchmark

## History
- 2026-11-17 b75: created from FastContext
