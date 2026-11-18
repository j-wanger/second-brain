---
name: After a prompt rewrite, check by script what had to survive verbatim
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
After an agent rewrites a prompt file, a script diffs before and after for content that must survive character for character (template constructs, root-path variables, frontmatter, protected sections); whether rules survived is left to a checker.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-toolsmith cut_check.py; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
