---
name: "Give a test writer an on-request definition lookup"
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Give a test-writing model a deterministic lookup: it names a file and symbol and gets the definition, instead of loading code into its context up front.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: an AST lookup; the note reports it roughly doubled coverage gain in the ablation
- notes/items/gh-plasma-umass-coverup.md: CoverUp's single get_info(name) tool returns a summarized class or function definition, following imports, with bodies elided

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
- 2026-11-16 b57: Sources line from CoverUp
- 2026-11-18 b149: Sources line from the CoverUp repo study
- 2026-11-18 f-b149: verifier b149 (log 19917): the b57 CoverUp note already cites get_info with bodies elided; the earlier note on the same repository already holds this on the item, so one repository was cited twice; plasma-umass__coverup line removed; statement unchanged
