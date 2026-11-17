---
name: Rebuild the skill listing from frontmatter before each turn
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Build the skill listing from each skill file's frontmatter, name plus description plus when-to-use, each entry cut to 500 characters, and inject it before every turn; a skill's body loads only when it is invoked.

## Sources
- sources/repos/ChenChiShui__selective-skill-invocation.md: bfcl/prompts.py

## History
- 2026-11-17 b90: created from the Skill or Skip repo
