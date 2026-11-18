---
name: A strict output tool matched a prompt-inlined schema on validity
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
Moving review output from a schema written into the prompt to a strict constrained-sampling output tool was flat: 30/30 schema-valid first attempts in both arms, and 10/10 against 10/10 for repair schemas.

## Sources
- sources/repos/kunchenguid__no-mistakes.md: benchmarks/issue-1284; one model, 10 repetitions per workload, not randomized; schema validity only, not finding recall

## History
- 2026-11-18 b136: created from the no-mistakes repo study
