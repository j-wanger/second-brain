---
name: Forced-in skills rarely move pass rate
aliases: [skills null result, skill anchoring]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: score-each-demand, as: evidence+}
---
Forcing one of 98 skills into a coding agent's prompt moved mean pass rate from 76.6% to 76.9%; 92 of 98 had no significant effect. Harmful skills anchored the agent on their own template, overriding the task's explicit instructions.

## Sources
- notes/items/gh-controllablemodel-swe-skills-bench.md: SWE-Skills-Bench, four agent-model setups, paper abstract; one run per cell, skill prepended at prompt start, hidden tests LLM-generated from the requirement doc

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
