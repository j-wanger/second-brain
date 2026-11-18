---
name: Load a convention only when the agent touches the files it governs
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Put each convention governing a nameable set of files in a rule file whose path glob loads it only when the agent touches a matching file; a scope a glob can express stays out of the always-loaded file.

## Sources
- sources/repos/javierbrea__eslint-plugin-boundaries.md: .agents/rules with paths globs, symlinked for a second harness (unmeasured)

## History
- 2026-11-17 b133: created from the eslint-plugin-boundaries repo study
