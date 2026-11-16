---
name: Agents built programs passing most reference tests but wrote weak suites for them
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Agents writing test suites from specs for 165 CLI programs reached at best 55.5% mutation score at 96% validity, others 50.1% or under 40%, while the same agents build implementations passing 86-93% of reference tests.

## Sources
- notes/items/gh-eth-sri-testsuitebench.md: paper section 3; 165 compiled CLI tools, about 74 mutants each
- notes/items/arxiv-org-abs-2610-13065.md: Table 2; 165 programs, about 74 mutants each; Opus at $10.56 per instance

## History
- 2026-11-16 b27: created from TestSuiteBench
- 2026-11-16 b34: Sources line from the TestSuiteBench paper
