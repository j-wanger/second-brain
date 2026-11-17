---
name: Record "passed on re-run" and "left the environment changed" as own states
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A test that failed then passed on re-run, or left files in its own temp folder, gets its own recorded state, not pass or fail. A strict switch turns each into a failure with its own exit code.

## Sources
- notes/items/gh-python-cpython-blob-main-lib-test-support-os-helper-py.md: regrtest's --fail-rerun and ENV_CHANGED with --fail-env-changed; each worker gets its own TMPDIR, listed after it exits; unmeasured
- notes/items/gh-python-cpython-pull-108896.md: the PR gives fail-then-pass exit 5, not 2; exit codes follow a fixed order, so a real failure or interrupt outranks it

## History
- 2026-11-16 b23: created from CPython regrtest
- 2026-11-16 b47: Sources line from the CPython --fail-rerun pull request
