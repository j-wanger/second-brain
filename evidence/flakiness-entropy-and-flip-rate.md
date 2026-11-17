---
name: Score flakiness by pass-rate entropy and flip rate within a version
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
  - {to: fix-the-flaky-head, as: technique}
---
Within a version (unchanged code, data and config), score each test by its pass-rate entropy and its flip rate between consecutive runs; average across versions and rank tests by the score to choose what to fix.

## Sources
- notes/items/2020-icse-conferences-org-details-icse-2020-software-engineering-in-practice-2-m.md: Apple's models as described by two later papers (full text closed); decay 0.1 tuned on Apple's data; with one run per version entropy is always 0, and with two runs entropy and flip rate agree; the abstract claims 44% less flakiness with under 1% loss in fault detection, method unverified; the note counts flakes only from same-commit reruns

## History
- 2026-11-16 b15: created from Apple's flaky-test ranking paper
- 2026-11-16 f-b51: attached to fix-the-flaky-head as technique (verifier b51, log 7773): ranking tests by the score to choose fixes is how that idea is carried out
