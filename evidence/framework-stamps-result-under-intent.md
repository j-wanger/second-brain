---
name: The framework, not the optimizer, writes each journal entry's result
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
The optimizer appends only its intent to the journal; after it stops, the framework stamps an objective RESULT line (outcome, delta, the exact tasks broken and fixed) under the entry, which later iterations read instead of self-reports.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: examples/skillsbench/run_full/JOURNAL.md; unmeasured

## History
- 2026-11-18 b156: created from the cap-evolve repo study
