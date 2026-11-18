---
name: A test-map skill raised resolution on a second model and agent
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Packaged as an agent skill and run with a different model and agent on 25 instances, a code-to-test map with a rule to run impacted tests raised resolution from 24% to 32% and generation from 40% to 68%.

## Sources
- sources/repos/pepealonso95__TDAD.md: paper.tex Phase 2; no significance tests; two baseline resolutions lost to non-determinism; regression 0% in both arms, so no regression effect

## History
- 2026-11-18 b148: created from the TDAD repo study
