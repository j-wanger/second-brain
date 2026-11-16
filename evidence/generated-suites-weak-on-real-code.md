---
name: Generated test suites reached far less mutation score than coverage
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On real Python files, the best model's generated tests reached 35.2% coverage but 18.8% mutation score, and only 7.5% of its suites passed in full.

## Sources
- notes/items/arxiv-org-abs-2410-00752.md: TestGenEval Table 2, GPT-4o, 1,210 code-test file pairs
- notes/items/gh-facebookresearch-testgeneval.md: the repo README gives the 35.2% average coverage headline for GPT-4o; white-box prompt with the whole source file

## History
- 2026-11-16 b25: created from TestGenEval
- 2026-11-16 b27: Sources line from the TestGenEval repo
