---
name: Nearly every agent failure on long tasks carried a validation gap
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Of 526 agent-caused failures on long-horizon tasks, 99.6% carried a validation-gap flag; in one, the agent's local loop showed 34,212 tests passed while the official suite ran stricter cases.

## Sources
- notes/items/arxiv-org-abs-2606-07682.md: one LLM judge labelled; the flag saturates; current code disagrees with the published labels

## History
- 2026-11-16 b33: created from SWE-Marathon
