---
name: Prove a flaky-test fix by forcing the failure first
kind: technique
attached_to:
  - {to: zero-count-bounds-the-rate, as: technique}
---
Instead of about 300 clean runs to show a 1% flake is fixed, insert a delay that makes the test fail every time, then show the fixed test passes with it.

## Sources
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: the authors' route; the 300-run figure is for 95% confidence

## History
- 2026-11-16 b43: created from Lam et al., flaky-test reruns (ISSRE 2020)
