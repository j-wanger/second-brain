---
name: A ported grader matched the original on the same agent outputs
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Regrading the same agent outputs with a benchmark's original evaluator and with its port to one harness framework gave identical resolved rates for three agents on 433 tasks: 20.55, 22.63 and 20.32; no agent ran on the original harness.

## Sources
- sources/repos/harbor-framework__harbor.md: adapters/swtbench README; eval-only parity because the original has no inference script; runs N/A; checks grading, not the agent harness

## History
- 2026-11-23 f-b179: verifier b179 (log 23166): split from benchmark-ports-matched-originals, which claims same-agent runs on both harnesses
