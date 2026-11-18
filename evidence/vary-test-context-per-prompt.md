---
name: Make several test-generation prompts from one file by varying the test context
kind: technique
attached_to:
  - {to: generation-unit-size-matters, as: technique}
---
From one code file, build four prompts differing in the tests shown: none (write the whole test file), the preamble only (write the first test), the file minus its last test, and the full file (write one extra test).

## Sources
- sources/repos/facebookresearch__testgeneval.md: inference/configs/instruct_prompt.py (unmeasured)

## History
- 2026-11-17 b125: created from the TestGenEval repo study
