---
name: An OS guard's false refusals had four causes, not one
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
An audit of all 18 false refusals by an OS-level guard found 9 from policy translation omissions or over-approximation, 4 from path-pattern lowering, 4 from harness-tool interactions and 1 judge error, not 17 from broad translation.

## Sources
- sources/repos/eunomia-bpf__ActPlane.md: rq2-fp-attribution.md; one primary model's traces; an independent model review disagreed on one case; some lowerings have since changed
- conflicts with: broad-rules-drove-false-refusals

## History
- 2026-11-17 b124: created from the ActPlane repo study
