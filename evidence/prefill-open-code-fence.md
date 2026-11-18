---
name: Prefill the reply with an open code fence
kind: technique
attached_to:
  - {to: better-contract-over-more-reasoning, as: technique}
---
For a chat model, prefill the assistant turn with a fixed response prefix and an open python code fence, cut at a splitter string, so the model continues straight into code.

## Sources
- sources/repos/evalplus__evalplus.md: provider/utility.py and codegen.py; the prefix says the script holds a self-contained function that passes the tests

## History
- 2026-11-17 b124: created from the EvalPlus repo study
