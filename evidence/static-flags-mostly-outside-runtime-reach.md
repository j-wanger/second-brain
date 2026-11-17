---
name: Most reviewer flags sat where runtime testing does not reach
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
  - {to: run-the-change-to-verify, as: evidence-}
---
Of 1,003 distinct AI-reviewer flags, 654 sat in files a runtime tester does not read (CI config, migrations, scripts, tests), 202 were unverified, and 47 matched runtime-proven defects.

## Sources
- notes/items/heal-dev-benchmark.md: flag validity was never checked

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark; static and runtime checks cover largely different ground
