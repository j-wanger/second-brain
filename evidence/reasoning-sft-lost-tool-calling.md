---
name: A long-reasoning fine-tune fell below its base on tool calling
kind: finding
attached_to:
  - {to: mix-agent-training-data, as: evidence+}
---
A 32B model fine-tuned on long reasoning traces scored below its instruct base on function calling (BFCL-v3 53.18 against 58.92) and instruction following (IFEval 75.79 against 78.74).

## Sources
- sources/repos/NovaSky-AI__SkyThought.md: README results table for Sky-T1-32B-Preview against Qwen-2.5-32B-Instruct; one run per benchmark, authors expect +/- 1% across settings

## History
- 2026-11-17 b100: created from the SkyThought repo study
