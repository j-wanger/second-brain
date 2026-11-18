---
name: State a pre-run cost estimate as a floor
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Estimate a run's cost before it starts from fixed heuristics (2000 prompt-overhead tokens, 7 tool rounds per file, 700 output tokens per round), label it a floor since tool use multiplies the prompt, and report real usage afterwards.

## Sources
- sources/repos/alibaba__open-code-review.md: agent/estimate.go; about 6 rounds per file observed, rounded up

## History
- 2026-11-17 b112: created from the open-code-review repo study
