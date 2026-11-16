---
name: Builds shipped with flaky failures drew far more crash reports
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
In Firefox, builds shipped with flaky test failures had a median of 234 crash reports; all-green builds had 2. The link is correlational.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 4, Table 7

## History
- 2026-11-16 b35: created from the flaky-test survey
