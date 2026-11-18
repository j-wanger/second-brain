---
name: Agents kept copying a deprecated format from the codebase's remaining examples
kind: finding
attached_to:
  - {to: examples-obey-their-rules, as: evidence+}
---
In one repository, coding agents kept creating test fixtures in a deprecated config format because many old-format fixtures remained; the project's response was to migrate the existing fixtures, not only to document the deprecation. Anecdotal, no count.

## Sources
- sources/repos/strictdoc-project__strictdoc.md: developer/tasks/20260621_remove_toml_config/task.md (task note, no occurrence count)

## History
- 2026-11-18 b158: created from the StrictDoc repo study
