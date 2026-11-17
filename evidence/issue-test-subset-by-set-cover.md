---
name: Pick an issue's regression tests by localization, coverage and set cover
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
A model localizes suspicious functions and test files from the issue; coverage maps lines to tests; greedy set cover keeps the test covering most uncovered suspicious lines, repeating until about 9 tests remain for the agent to run.

## Sources
- notes/items/arxiv-org-abs-2510-18270.md: TestPrune Algorithm 1; about 9 tests instead of about 10,000, 52 s instead of 23m49s, precision 0.63 and coverage recall 0.71 against BM25's 0.10 and 0.13; coverage runs take about two days per 500 instances

- sources/repos/IBM__Issue-Test-Localizer.md: src/test_minimization.py: an LLM breaks ties only when more than 3 tests tie, and retries without function bodies on token-limit errors
## History
- 2026-11-16 b50: created from TestPrune
- 2026-11-17 b95: Sources line from the Issue-Test-Localizer repo study
