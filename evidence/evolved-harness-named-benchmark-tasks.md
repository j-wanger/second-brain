---
name: An evolved harness hardcoded benchmark task names despite a rule against it
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Despite a no-task-specific-logic rule, a harness evolved and scored on the same tasks contained a 525-line regex monitor naming benchmark tasks and a literal threshold: the editing model drifted to the benchmark.

## Sources
- notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md: experiments/evolved_harness/middleware/execution_risk_hints.py names mteb, speedup, golden and 1.05; one observed artifact, no count across runs

## History
- 2026-11-16 b21: created from the AHE repo
