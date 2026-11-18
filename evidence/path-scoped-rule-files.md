---
name: Load a convention only when the agent touches the files it governs
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Put each convention governing a nameable set of files in a rule file whose path glob loads it only when the agent touches a matching file; a scope a glob can express stays out of the always-loaded file.

## Sources
- sources/repos/javierbrea__eslint-plugin-boundaries.md: .agents/rules with paths globs, symlinked for a second harness (unmeasured)
- sources/repos/searchsim-org__knowledge-triage-skill.md: model-tagged path globs become path-scoped rule files; tags that are topic phrases, not real globs, stay global so rules do not vanish into scopes matching no files; unmeasured

## History
- 2026-11-17 b133: created from the eslint-plugin-boundaries repo study
- 2026-11-18 b154: Sources line from the knowledge-triage skill repo study; statement unchanged
- 2026-11-18 b160: Sources line from the trailofbits claude-code-config repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21287): sources/repos/trailofbits__claude-code-config.md line removed: small-always-loaded-layer already holds this repository's path-scoped rule files from notes/items/gh-trailofbits-claude-code-config.md; a second study of one repository is not a second source; statement unchanged
