---
name: Input was nearly all of a coding agent's tokens, and cost per task varied hugely
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Across 3000 OpenHands trajectories, by a characters/4 estimate, 99.3% of tokens were input and per-instance cost varied up to 492x; Sonnet 4 used 1.89M tokens per instance against GPT-5's 0.70M.

## Sources
- sources/repos/SAILResearch__swe-agent-subset-selection.md: six model runs on SWE-Bench Verified; tool outputs capped at 10,000 tokens; not provider-billed

## History
- 2026-11-17 b103: created from the subset-selection replication package
