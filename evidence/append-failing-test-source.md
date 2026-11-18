---
name: Append the failing tests' source to a failed test run
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a test command exits non-zero, append the source of up to 3 failing tests found in the output, so the next attempt sees what the test sets up.

## Sources
- sources/repos/hyang0129__onlycodes.md: codebox.py; the comment calls missing test context the biggest cause of wasted retry loops (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
