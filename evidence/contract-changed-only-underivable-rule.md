---
name: An instruction file changed quality only on a rule the code did not show
kind: finding
attached_to:
  - {to: note-what-the-record-lacks, as: evidence+}
---
5 runs per arm on one toy task scored 4.8 without an instruction file and 5.0 with it, differing only on a CHANGELOG rule (4/5 vs 5/5); turns were 5.6 without and 3.8 with, cost $0.09 vs $0.08.

## Sources
- notes/items/gh-antoga-agents-contract.md: bench/results.json; one task, one model, the author calls it not significant; the model found the DO NOT EDIT comment and test runner itself

## History
- 2026-11-17 b73: created from the agents-contract repo study
- 2026-11-17 f-b73: verifier b73 (log 11205): attached to note-what-the-record-lacks instead of the dropped load-only-what-the-agent-cannot-derive; statement names which arm had which score
