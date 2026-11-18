---
name: Generated lint rules that existing code broke never reached the blocking loop
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
A skill that turned docs into lint rules found 6 of 6 known rules, but only 1 of 6 reached the blocking loop: rules the existing code broke were set to warning, and the loop blocks only errors.

## Sources
- sources/repos/clirimajeti__agent-rules-bench.md: one Opus session per target, three projects; a later run with a separate suggestions layer put all 6 in the loop

## History
- 2026-11-17 b119: created from the agent-rules-bench repo study
