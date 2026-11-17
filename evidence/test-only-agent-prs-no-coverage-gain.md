---
name: Agent pull requests that only added tests did not raise coverage
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Across 386 built Python agent pull requests that changed only tests, project coverage was no higher after: 26.2% before against 21.0% after, with 182 improving and p = 1.000.

## Sources
- sources/repos/SageSELab__Agentic-Pull-Request-Test-Coverage.md: python-pr-analysis/test_only_table.tex; project-level coverage, not diff coverage; the repo does not explain the mean drop

## History
- 2026-11-17 b104: created from the agentic PR coverage repo study
