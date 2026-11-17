---
name: Write the task statement from the patch without its specifics
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Have a model rewrite each task statement from the gold patch as a pull request description of the problem and what correctness requires, naming no files, symbols, line numbers, commit hashes or code.

## Sources
- sources/repos/SWE-rebench__SWE-rebench-V2.md: prompts/annotations/pr_description.j2 (unmeasured in the repo)

## History
- 2026-11-17 b104: created from the SWE-rebench V2 repo study
