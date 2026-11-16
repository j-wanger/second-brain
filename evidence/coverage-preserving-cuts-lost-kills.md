---
name: A suite cut that kept coverage lost mutant kills
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Reducing suites to keep statement coverage cut a median 62.9% of tests and lost a median 3.5% of mutant kills, at most 20.5%. Keeping kills instead cut 51.0%, losing a median 2.1% of statements.

## Sources
- notes/items/doi-org-10-1145-2635868-2635921.md: FSE 2014, 18 Java projects, PIT with equivalent mutants left in; keeping both cut 48.3% with no loss

## History
- 2026-11-16 b35: created from the test-suite reduction trade-offs paper
