---
name: Existing tests ran few of the lines agents changed
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In agent-opened pull requests, existing tests covered 61.5% of changed lines in Java and 27.0% in Python; in 64.8% of Python PRs no changed line ran. Error handling was missed most: Try-Catch 86.0% (Java) and 81.0% (Python).

## Sources
- notes/items/arxiv-org-abs-2607-18057.md: 213 Java and 1,664 Python merged PRs from five agents; Throw lines missed 67.5% and 82.3%; no per-agent breakdown, small Java repos, only 44 of 69 repos built
- sources/repos/SageSELab__Agentic-Pull-Request-Test-Coverage.md: miss-category-side-by-side.tex; Java try-catch is only 43 lines

## History
- 2026-11-16 b13: created from the agentic PR coverage study
- 2026-11-17 b104: Sources line from the agentic PR coverage repo study
