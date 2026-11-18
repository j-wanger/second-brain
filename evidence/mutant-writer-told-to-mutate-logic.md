---
name: Tell the mutant writer to mutate the logic, not game the target test
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
An agent writing a mutant for one target test must change the logic that produces the behaviour: no detecting the test environment or test name, no literals copied from the test, no post-processing a correct result into a wrong one.

## Sources
- sources/repos/eth-sri__testsuitebench.md: mutants.py; each mutant aims at a singleton kill set and must be a rule a re-implementer could plausibly get wrong across all inputs in its class

## History
- 2026-11-17 b124: created from the TestSuiteBench repo study
