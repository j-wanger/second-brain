---
name: Hold the injected instruction fixed and vary only the separator
kind: technique
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: technique}
---
Build an injection attack ladder that keeps the injected instruction byte-identical and varies only the separator before it: none, escaped newlines, context-ignoring, fake completion, and all combined, so differences come from the separator alone.

## Sources
- sources/repos/VUAISec__ARCBench.md: compactor-targeted attacks; the instruction is to omit the rule from the summary; unmeasured in the repo

## History
- 2026-11-17 b107: created from the ARCBench repo study
