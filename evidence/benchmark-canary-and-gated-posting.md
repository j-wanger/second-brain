---
name: Gate benchmark posting and mark it with canary strings
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Keep a benchmark's tasks out of training data by posting them behind a password and marking them with canary strings, and keep private task sets unpublished.

## Sources
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: OpenAI's stated lesson
- conflicts with: models-reproduce-gold-patches
- notes/items/gh-harbor-framework-terminal-bench-2.md: a canary GUID in every Dockerfile, test and solution file
- notes/items/gh-scaleapi-swe-bench-pro-os.md: SWE-bench Pro publishes only a public split and keeps held-out and private commercial splits unreleased
- sources/repos/harbor-framework__terminal-bench-2.md: fix-git Dockerfile carries the terminal-bench-canary GUID
- sources/repos/huangd1999__UnLeakedTestBench.md: UnLeakedTestBench withholds its ground-truth tests so they cannot leak into future training sets
- sources/repos/microsoft__Loopsbench.md: each task file carries a loopsbench canary GUID and a never-in-training-corpora line

## History
- 2026-11-16 b10: created from OpenAI's SWE-bench posts
- 2026-11-16 b21: Sources line from Terminal-Bench 2.0; statement unchanged
- 2026-11-16 b23: Sources line from SWE-bench Pro; statement unchanged
- 2026-11-17 b130: Sources line from the Terminal-Bench 2.0 repo study
- 2026-11-17 b131: Sources line from the UnLeakedTestBench repo study
- 2026-11-18 b140: Sources line from the LoopsBench repo study
