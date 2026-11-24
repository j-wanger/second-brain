---
name: Arms run back-to-back on one subscription scored 0% when its limit ran out
kind: finding
attached_to:
  - {to: separate-environment-faults, as: evidence+}
---
Run back-to-back on one subscription, a 50-instance baseline reached 46% patch generation, then the next two arms, with 3.5x and 5.5x larger prompts, got 0% because every instance hit the session limit.

## Sources
- sources/repos/pepealonso95__TDAD.md: SESSION_MANAGEMENT_GUIDE.md; one run of 50 instances per arm; the 0% is an infrastructure failure, not an arm effect; tokens per instance estimated from prompt size

## History
- 2026-11-23 b179: created from TDAD note item 24 (measurement lens)
