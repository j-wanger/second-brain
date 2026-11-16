---
name: Coverage-based selection missed code run at import
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A coverage-based test selector pins, with a strict expected-failure test, that module-level code run at import is not credited to any test, so a changed constant there selects nothing; data files tests read are also unseen (inferred).

## Sources
- notes/items/gh-tarpas-pytest-testmon.md: test_changed_constants_module in tests/test_testmon.py

## History
- 2026-11-16 b38: created from pytest-testmon
