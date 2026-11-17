---
name: An instruction file changed quality only on a rule the code did not show
kind: finding
attached_to:
  - {to: load-only-what-the-agent-cannot-derive, as: evidence+}
---
With and without an instruction file, 5 runs per arm on one toy task scored 4.8 vs 5.0, differing only on a CHANGELOG rule (4/5 vs 5/5); turns were 5.6 vs 3.8, cost $0.09 vs $0.08.

## Sources
- notes/items/gh-antoga-agents-contract.md: bench/results.json; one task, one model, the author calls it not significant; the model found the DO NOT EDIT comment and test runner itself

## History
- 2026-11-17 b73: created from the agents-contract repo study
