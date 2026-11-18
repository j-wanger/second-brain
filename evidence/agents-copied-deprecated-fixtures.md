---
name: Agents kept writing a deprecated format while old examples remained
kind: finding
attached_to:
  - {to: examples-obey-their-rules, as: evidence+}
---
In one repository, coding agents kept creating test fixtures in a deprecated config format; the project, implying the remaining old-format fixtures were the cause, chose to migrate them rather than only document the deprecation. Anecdotal, no count.

## Sources
- sources/repos/strictdoc-project__strictdoc.md: developer/tasks/20260621_remove_toml_config/task.md (task note, no occurrence count)

## History
- 2026-11-18 b158: created from the StrictDoc repo study
- 2026-11-18 f-b158: verifier b158 (log 20938): cause hedged; the task note states the behaviour and the remedy but not that the remaining fixtures caused it, so that is now the project's implied reading, not an observed cause; name reworded to match
