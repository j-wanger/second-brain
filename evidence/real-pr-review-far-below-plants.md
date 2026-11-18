---
name: A reviewer scored far lower on real pull requests than on planted bugs
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence-}
---
On real pull requests scored by an external benchmark's evaluator, one model reviewer reached 22.8% precision, 5.2% recall and a 77.2% noise rate, far below its recall on the tool's own planted-bug cases.

## Sources
- sources/repos/openqodex__openqodex.md: docs/benchmark-results.md; one run, dev subset, 3 repeats; recall not yet ruled by humans; noise counts findings matching no reference comment

## History
- 2026-11-18 b147: created from the OpenQodex repo study
