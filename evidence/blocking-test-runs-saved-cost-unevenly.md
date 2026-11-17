---
name: Blocking test runs saved one agent most of its cost, another little
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Hard-blocking test commands, Claude Code resolved 63 vs 67 while saving 62% of tokens and 54% of wall time; barring tests saved Codex only 0.9-13.5% of tokens and at most 7.8% of time.

## Sources
- notes/items/arxiv-org-abs-2606-26978.md: To Run or Not to Run, section 4.2.2 and Table 7; savings depend on how many and how slow the agent's runs are

## History
- 2026-11-16 b51: created from To Run or Not to Run
