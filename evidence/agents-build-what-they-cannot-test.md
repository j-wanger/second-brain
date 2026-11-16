---
name: Agents built programs passing most reference tests but wrote weak suites for them
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Agents writing test suites from specs for 165 CLI programs reached at best 55.5% mutation score at 96% validity, others 50.1% or under 40%, while the same agents build implementations passing 86-93% of reference tests.

## Sources
- notes/items/gh-eth-sri-testsuitebench.md: paper section 3; 165 compiled CLI tools, about 74 mutants each

## History
- 2026-11-16 b27: created from TestSuiteBench
