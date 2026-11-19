---
name: Dilution up to 100k tokens did not cut multi-hop accuracy in one test
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence-}
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: measure-effective-context-length, as: evidence-}
---
On synthetic codebases, a frontier model and Haiku were 100% correct on a 3-hop retrieval with three traps from about 10k to 100k tokens (5 seeds). Routing's gain was 68 to 1296 times less context, not accuracy.

## Sources
- sources/repos/sumanyumuku98__Nerveplane.md: HARD-RETRIEVAL.md and results.md; Claude models only; the authors expect a gap beyond about 200k tokens, with aggregation or weaker models, untested
- conflicts with: long-context-degrades

## History
- 2026-11-18 b158: created from the Nerveplane repo study
- 2026-11-18 f-assess: attached to measure-effective-context-length as evidence- (assessment item 2); no accuracy loss from 10k to 100k tokens on one workload: there the usable length was not below the tested range; existing attachments kept, as the finding still bears on them
