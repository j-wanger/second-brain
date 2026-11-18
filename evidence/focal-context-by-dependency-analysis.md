---
name: Build a generator's context from static dependency analysis
status: dropped
dropped_why: "verifier b109 (log 15503): a one-shot generator prompt is not context loaded every turn, and no idea holds how to assemble a one-shot prompt's context"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Assemble a test generator's context by static analysis: the focal method's source, its class's fields and constructors, only the same-class methods it invokes, and dependency classes followed to a set depth.

## Sources
- sources/repos/ZJU-ACES-ISE__chatunitest-core.md: AbstractRunner.java, dependency depth configurable; unmeasured

## History
- 2026-11-17 b109: created from the chatunitest-core repo study
- 2026-11-17 f-b109: dropped (verifier b109, log 15503): not keep-loaded-context-small, whose context is loaded every turn (verifier b106 log 15172); no idea holds one-shot prompt context assembly, logged as a store_gap
