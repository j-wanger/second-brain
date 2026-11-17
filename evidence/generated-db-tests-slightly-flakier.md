---
name: "Model-amplified database tests were slightly flakier than existing ones"
kind: finding
attached_to:
  - {to: check-new-tests-for-flakiness, as: evidence+}
---
Model-amplified tests for four database systems were flaky at 0.05% to 0.71% per system, slightly above the existing C++ baseline (HANA 0.07%, MySQL 0.61%).

## Sources
- notes/items/arxiv-org-abs-2601-08998.md: 30 reruns, one prompt, two models, small flaky counts

## History
- 2026-11-16 b55: created, from the DBMS generated-test flakiness note
