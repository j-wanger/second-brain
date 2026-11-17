---
name: Deny a test command piped without pipefail
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Before a shell call runs, deny a test command piped without pipefail or followed by `||`, since the pipe or fallback hides the test's exit status.

## Sources
- notes/items/gh-primefoldtools-andon.md: pipe_guard_hook.py, a pre-tool hook; off by default
- sources/repos/PrimeFoldTools__Andon.md: hooks/pipe_guard_hook.py; the deny tells the agent how to rerun the command honestly

## History
- 2026-11-16 b38: created from Andon
- 2026-11-17 b102: Sources line from the Andon repo study
