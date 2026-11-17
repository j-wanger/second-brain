---
name: "Find methods the tests run but never check"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Replace each method's whole body with one type-checked return (empty, null, a constant, the first argument). A method whose covering tests all still pass is pseudo-tested: run but never checked. A coarse floor check, not a quality score.

## Sources
- notes/items/gh-stamp-project-pitest-descartes.md: Descartes, after Niedermayr et al. 2016; the authors call it not a replacement for classic mutation testing
- notes/items/gh-stamp-project-pitest-descartes.md: operators/*.java: one mutant per method and applicable operator; canMutate checks the return type
- notes/items/gh-stamp-project-pitest-descartes.md: MethodClassification.java rolls up per method: tested, pseudo-tested, partially-tested, not-covered, error; covering test names kept
- notes/items/arxiv-org-abs-2606-28430.md: Building to the Test stubs a library's state method to a no-op and reruns that part's tests; tests that still pass never exercised the library

- notes/items/arxiv-org-abs-1807-05030.md: the paper's extreme transformations: void bodies emptied, value-returning bodies replaced by constants by type (null, true/false, 0/1, "" and "A", an empty array); getters, setters, hashCode, deprecated and generated methods skipped

## History
- 2026-11-16 b28: created, from Descartes
- 2026-11-16 b28: Sources line added, second line from Descartes (operator set)
- 2026-11-16 b28: Sources line added, third line from Descartes (per-method roll-up)
- 2026-11-16 b51: Sources line from Building to the Test; statement unchanged
- 2026-11-16 b54: gained a Sources line from the pseudo-tested methods study
