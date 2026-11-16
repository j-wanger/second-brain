---
name: Deny a test command piped without pipefail
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Before a shell call runs, deny a test command piped without pipefail or followed by `||`, since the pipe or fallback hides the test's exit status.

## Sources
- notes/items/gh-primefoldtools-andon.md: pipe_guard_hook.py, a pre-tool hook; off by default

## History
- 2026-11-16 b38: created from Andon
