---
name: Block changes to validated files once the final check passes
kind: technique
attached_to:
  - {to: freeze-accepted-stages, as: technique}
---
When a shell command described as a final check exits 0, record the files it covered; then block any later delete, rewrite, generator rerun or git-history edit on them with a distinct error.

## Sources
- sources/repos/china-qijizhifeng__agentic-harness-engineering.md: evolved harness run_shell_command.py, exit code 90 POST_SUCCESS_STATE_GUARD; produced by the evolution loop (unmeasured)

## History
- 2026-11-17 b118: created from the AHE repo study
