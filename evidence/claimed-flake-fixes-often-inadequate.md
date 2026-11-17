---
name: Some claimed flaky-test fixes were inadequate
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
Four flaky tests were fixed twice because each first fix was inadequate; developers rarely reproduced the flake locally and guessed at the fix, so a closed record did not mean a fixed test.

## Sources
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: Sec. 4.3; the dataset's 1,040 'fixed' tests are only removals from the suppression file

## History
- 2026-11-16 b48: created from the Microsoft flaky-test lifecycle study
- 2026-11-16 f-b48: renamed to 'Some claimed flaky-test fixes were inadequate' (verifier b48, log 7113): four tests, not often
