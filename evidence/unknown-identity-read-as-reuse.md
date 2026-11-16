---
name: Reading an unknown identity as a mismatch raised false errors
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
A process-identity check that treated an unreadable start time as reuse raised false "PID reused" errors; the fix made the compare three-way: same, different or unknown.

## Sources
- notes/items/gh-giampaolo-psutil.md: gh-2895; one reported bug class, no count

## History
- 2026-11-16 b36: created from psutil
