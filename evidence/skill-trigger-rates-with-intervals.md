---
name: Measure skill triggering as fire and false-fire rates
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Run each labelled prompt repeatedly as a fresh one-turn session with only the skill tool, take the first skill called, and report fire and false-fire rates with Wilson 95% intervals and a matrix of intended against fired skill.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: tools/trigger-map.mjs (unmeasured)

## History
- 2026-11-17 b133: created from the config-drift-checker repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): evaluates description routing with fire and false-fire rates
