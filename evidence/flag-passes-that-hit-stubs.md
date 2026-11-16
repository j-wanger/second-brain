---
name: Record stub hits so a pass that touched one counts as weak
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When the test environment reports unimplemented features instead of throwing, listen for those reports during grading and record each in the run's ledger, so a test that passes while hitting a stub shows as weak evidence.

## Sources
- notes/items/gh-jsdom-jsdom.md: jsdom sends a not-implemented error to its virtual console and does not throw; recording it is proposed, not run

## History
- 2026-11-16 b22: created from jsdom
