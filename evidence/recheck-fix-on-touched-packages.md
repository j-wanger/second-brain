---
name: "Re-check a fix with the proving test and every touched package's tests"
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
After a proposed fix, re-run the test that proved the problem on the patched change, plus the tests of every package the patch touched, with commands built from the edit paths only.

## Sources
- notes/items/gh-saphan-ai-proven.md: Proven internal/agent/fixer and internal/testrun/breakage.go

## History
- 2026-11-16 b28: created, from Proven
