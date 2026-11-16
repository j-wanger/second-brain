---
name: "Give a test writer an on-request definition lookup"
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Give a test-writing model a deterministic lookup: it names a file and symbol and gets the definition, instead of loading code into its context up front.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: an AST lookup; the note reports it roughly doubled coverage gain in the ablation

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
