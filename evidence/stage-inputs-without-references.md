---
name: Stage agent inputs into a cleanroom copy
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Before mounting inputs for an agent, copy them into a clean tree without git history, reference-binary names, hard links to excluded binaries, or symlinks leaving the tree, so the agent cannot find the program it must specify or test.

## Sources
- sources/repos/eth-sri__testsuitebench.md: reference_isolation.py; explicit binary mode keeps the supplied executable but still strips git history and harness backups

## History
- 2026-11-17 b124: created from the TestSuiteBench repo study
