---
name: Structured code context cut read tokens against whole files
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: evidence+}
---
On one 26-file project, structured code context (syntax tree, call graph) instead of whole-file reads cut tokens from 187,760 to 21,580 (89%) over four scenarios: 22% for one file, 99% for a function plus callees.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: docs/TLDR.md; the baseline is whole-file reads, not grep plus partial reads; tokens only, no task success; other docs claim 95% or 85%

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): structured code context tool vs whole-file reads
- 2026-11-19 f-b169: verifier b169 (log 22785): unclear settled by reading sources/repos/parcadei__Continuous-Claude-v3.md (docs/TLDR.md): the arms are a structural summary against whole-file reads of the same code, a single-input reducer; moved from tool-interface-is-context to reduce-bulky-input-before-the-model-reads-it (evidence+, tokens only)
