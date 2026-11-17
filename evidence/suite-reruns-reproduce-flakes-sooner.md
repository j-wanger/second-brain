---
name: Rerunning the whole suite reproduced flaky failures in fewer reruns than running the test alone
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Whole-suite reruns reproduced at least 82% of flaky failures within 2 reruns; running the failed test alone needed 5 reruns to reach 82%.

## Sources
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: 26 Java modules, same-VM batches of back-to-back runs

## History
- 2026-11-16 b43: created from Lam et al., flaky-test reruns (ISSRE 2020)
