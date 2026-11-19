---
name: A test selector caught nearly every failure but skipped little time
kind: finding
attached_to:
  - {to: validate-test-selection-against-full-suite, as: evidence+}
---
On one connected codebase, a test selector caught 2,049 of 2,050 failures but skipped only an estimated 0.2 to 0.6% of test time; savings followed package boundaries.

## Sources
- notes/items/gh-pramodbasavarajmenasi-siftwise.md: the author's own numbers on rdflib; the tool is a month old
- sources/repos/PramodBasavarajMenasi__siftwise.md: docs/eval-results.md, 140 of 141 failures in the 18 runs that went selective; time skipped fell from 10-19% in a first round with misses to 0.2-0.6% once complete

## History
- 2026-11-16 b38: created from siftwise
- 2026-11-17 b102: Sources line from the siftwise repo study; statement's time-skipped range corrected to the final round's 0.2 to 0.6% (was 0.6 to 10%)
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: misses were rare but the saving small: the saving clause must be measured too
