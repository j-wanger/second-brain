---
name: Pure read-only predicates gate each tool call
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Run cheap, side-effect-free, read-only predicates on each proposed tool call and current state, short-circuit with the first rejection winning, and return a rejection as an error tool message naming the gate and reason.

## Sources
- sources/repos/cvikasreddy__reason-less-verify-more-code.md: src/gates/base.py and src/eval/gates_runtime.py; a gate that raises is treated as allow; unmeasured

## History
- 2026-11-17 b120: created from the Reason Less, Verify More code repo
