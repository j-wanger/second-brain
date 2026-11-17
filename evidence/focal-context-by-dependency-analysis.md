---
name: Build a generator's context from static dependency analysis
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Assemble a test generator's context by static analysis: the focal method's source, its class's fields and constructors, only the same-class methods it invokes, and dependency classes followed to a set depth.

## Sources
- sources/repos/ZJU-ACES-ISE__chatunitest-core.md: AbstractRunner.java, dependency depth configurable; unmeasured

## History
- 2026-11-17 b109: created from the chatunitest-core repo study
