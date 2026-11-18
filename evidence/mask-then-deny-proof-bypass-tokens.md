---
name: "Mask comments and strings, then deny proof-bypass tokens"
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
Before compiling model-written proof code, mask its comments and string literals, then reject it if a regex finds proof-bypassing or capability tokens such as sorry, axiom, native_decide, IO or set_option.

## Sources
- sources/repos/prmbiy__specguard.md: lean/safety.py _FORBIDDEN applied to code_only(source); unmeasured

## History
- 2026-11-18 b149: created from the SpecGuard repo study
