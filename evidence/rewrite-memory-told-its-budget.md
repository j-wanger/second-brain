---
name: Tell the memory rewriter its output budget, and fall back to raw on failure
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When a model rewrites stored memory each step (keep what still holds, update what new interactions contradict, add new), state its output token budget in the prompt, matching the hard cap, and append the raw interactions if the call fails.

## Sources
- sources/repos/meituan-longcat__vitabench-2.0.md: rewrite_memory.py and memory_update_prompt.yaml; the code comment says the cap otherwise truncates silently (unmeasured)

## History
- 2026-11-18 b140: created from the VitaBench 2.0 repo study
