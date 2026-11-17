---
name: Broadly written rules drove most false refusals
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
An OS-level guard refused 18 of 76 compliant traces; the authors blame 17 on rules written too broadly, and one rule-revision round recovered 26 of 28 misses.

## Sources
- notes/items/gh-eunomia-bpf-actplane.md: ActPlane paper; a false-refusal rate near 24% would stop one in four compliant actions

## History
- 2026-11-16 b45: created from the ActPlane study
