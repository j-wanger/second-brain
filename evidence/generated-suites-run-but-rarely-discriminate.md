---
name: Generated test suites mostly ran but seldom separated bug from fix
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Model-generated test suites applied and ran 75-99% of the time, but only 10-59% failed on the bug and passed on the fix.

## Sources
- notes/items/arxiv-org-abs-2605-22175.md: SWE-Mutation Tables 2-3; the paper has internal number inconsistencies
- sources/repos/Sunny4Coding__SWE-Mutation.md: README tables; on Mini-SWE-Agent one model's suites ran 59.80% of the time and separated bug from fix only 8.00%

## History
- 2026-11-16 b26: created from SWE-Mutation
- 2026-11-17 b105: Sources line from the SWE-Mutation repo study
