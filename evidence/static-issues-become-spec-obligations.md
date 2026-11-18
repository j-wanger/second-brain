---
name: Turn static-analysis issues into failing obligations in the spec
kind: technique
attached_to:
  - {to: agree-done-before-work, as: technique}
---
Before the first agent runs, find task-relevant files by the interface symbols the task names, run a static analyzer on them, and put the issues in the spec writer's prompt, requiring a failing obligation for every static issue.

## Sources
- sources/repos/zhu-zhu-ding__CodeSpec.md: codespec/static_analysis.py runs pyflakes on the scoped files; prompts.py asks for one failing obligation per issue (unmeasured)

## History
- 2026-11-18 b165: created from the CodeSpec repo study
