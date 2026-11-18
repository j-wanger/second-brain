---
name: Build a generator's context from static dependency analysis
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Assemble a test generator's context by static analysis: the focal method's source, its class's fields and constructors, only the same-class methods it invokes, and dependency classes followed to a set depth.

## Sources
- sources/repos/ZJU-ACES-ISE__chatunitest-core.md: AbstractRunner.java, dependency depth configurable; unmeasured

## History
- 2026-11-17 b109: created from the chatunitest-core repo study
- 2026-11-17 f-b109: dropped (verifier b109, log 15503): not keep-loaded-context-small, whose context is loaded every turn (verifier b106 log 15172); no idea holds one-shot prompt context assembly, logged as a store_gap
- 2026-11-17 f-fix-b111: restored and attached to the new idea assemble-one-shot-prompt-by-part (verifier fix-b111, log 16185): the source supports the technique, and a store_gap of no idea covering it makes the outcome new, not dropped
