---
name: An agent that only echoed the instruction earned verifier credit
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In an audit of an enterprise-scale benchmark, a null agent that only repeated each instruction got credit from some verifiers; one gave full marks because its checker searched for vocabulary already in the prompt.

## Sources
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: author-system audit; how many verifiers were affected is not stated

## History
- 2026-11-18 b155: created from the engineering-reliable-coding-agents repo study
