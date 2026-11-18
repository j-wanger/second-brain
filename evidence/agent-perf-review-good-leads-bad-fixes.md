---
name: "An agent's performance review found good places to look but unreliable fixes"
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In one maintainer's account of an LLM-guided performance pass, the suggested places to optimize were always worth considering, but every fix needed re-assessment: some were incorrect, saved no useful time, or made the bundle 10x larger.

## Sources
- sources/repos/dubzzz__fast-check.md: release blog for fast-check 4.9.0; one project, qualitative, no count of accepted fixes; the +50% speedup mixes agent and human work

## History
- 2026-11-17 b122: created from the fast-check repo note
