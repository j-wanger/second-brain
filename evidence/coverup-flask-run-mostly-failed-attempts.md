---
name: "One coverage-loop run kept a minority of its test attempts"
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
On Flask, one coverage-guided test-writing run with gpt-4o-2024-05-13 raised coverage from 90.9% to 94.4% in about a minute for about $4.19; of its test attempts, 55 were kept, 122 failed and 20 added no coverage.

## Sources
- sources/repos/plasma-umass__coverup.md: README example run; one package, one model, one run; the full evaluation is in the paper, not the repo

## History
- 2026-11-18 b149: created from the CoverUp repo study
