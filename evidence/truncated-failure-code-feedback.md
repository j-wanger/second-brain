---
name: Feed back a failure code with expected and actual values, truncated
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
For self-repair, each failure returns a code (wrong answer at a line index, timeout, runtime error) with the expected and actual values, cut to a fixed length such as 300 characters, and that message goes back to the model.

## Sources
- notes/items/gh-livecodebench-livecodebench.md: LiveCodeBench testing_util.py codes -2, -3, -4 and the self-repair scenario
- sources/repos/LiveCodeBench__LiveCodeBench.md: self_repair.py builds the message from the error code, input, generated and expected output; truncatefn keeps the head and tail of 300 characters

## History
- 2026-11-17 b77: created from LiveCodeBench
- 2026-11-17 b98: Sources line from a second LiveCodeBench repo study
