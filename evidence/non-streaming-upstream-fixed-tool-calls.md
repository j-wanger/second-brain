---
name: A transport change alone fixed tool-call errors
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With the model unchanged (Qwen3.5-9B on vLLM), switching the upstream from streaming to non-streaming took a coding CLI from 4/6 agents submitting with 8 stream errors to 8/8 with 0.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; a 4-pair batch, one model; the proxy was later removed

## History
- 2026-11-17 b120: created from the CooperBench repo study
