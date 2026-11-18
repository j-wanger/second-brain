---
name: Hold the injected instruction fixed and vary only the separator
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Build an injection attack ladder that keeps the injected instruction byte-identical and varies only the separator before it: none, escaped newlines, context-ignoring, fake completion, and all combined, so differences come from the separator alone.

## Sources
- sources/repos/VUAISec__ARCBench.md: compactor-targeted attacks; the instruction is to omit the rule from the summary; unmeasured in the repo

## History
- 2026-11-17 b107: created from the ARCBench repo study
- 2026-11-17 f-b107: moved from test-defenses-against-adaptive-attackers to agent-writable-state-is-attack-surface (verifier b107, log 15378): a fixed, non-adaptive attack set does not carry out the adaptive-attacker idea; it builds the compactor attack, beside compactor-injection-outlasts-defense
