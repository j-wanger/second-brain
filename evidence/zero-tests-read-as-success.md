---
name: A run with zero tests and exit 0 was read as success
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
In one agent workflow plugin's recorded failures, a test run that exited 0 having collected zero tests was read as success.

## Sources
- notes/items/gh-jisuzzzz-haechi.md: F002 in evals/failures.md; the count parser was built from it

## History
- 2026-11-16 b45: created from the haechi study
