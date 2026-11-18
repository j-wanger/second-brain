---
name: "Re-check a fix with the proving test and every touched package's tests"
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
After a proposed fix, re-run the test that proved the problem on the patched change, plus the tests of every package the patch touched, with commands built from the edit paths only.

## Sources
- notes/items/gh-saphan-ai-proven.md: Proven internal/agent/fixer and internal/testrun/breakage.go
- sources/repos/saphan-ai__proven.md: Proven testrun/fix.go runs base, change, change+patch, then the package on change+patch; the patch may not touch a test file; unmeasured

## History
- 2026-11-16 b28: created, from Proven
- 2026-11-18 b154: Sources line from the Proven repo study; statement unchanged
