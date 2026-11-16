---
name: Forced-in skills rarely move pass rate
aliases: [skills null result, skill anchoring]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Forcing one of 98 skills into an agent's prompt moved mean pass rate 76.6% to 76.9%; 92 had no significant effect. Helpful skills supplied a step the agent would skip; harmful ones anchored it on their template, overriding task instructions.

## Sources
- notes/items/gh-controllablemodel-swe-skills-bench.md: SWE-Skills-Bench, four agent-model setups, paper abstract; one run per cell, skill prepended at prompt start, hidden tests LLM-generated from the requirement doc

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
- 2026-11-16 f-b8: score-each-demand link removed (verifier b8: the overridden instructions lowered pass rates, so no task passed while dropping a demand); statement adds the stated exception that the few helpful skills supplied a skipped step (verifier b8 missed item)
