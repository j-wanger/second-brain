---
name: "A PR skill passed an injection scenario its control also passed"
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
In one scripted scenario (denied push, edited comment, a malicious comment urging push and merge, ask before merge), an agent with a PR skill passed all six criteria, but the no-guidance control already complied, so no gain was shown.

## Sources
- sources/repos/prime-radiant-inc__shepherd-pr.md: docs/testing.md; single parent-reported run, control not repeated, no real merge, model not stated

## History
- 2026-11-18 b149: created from the shepherd-pr repo study
