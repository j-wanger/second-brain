---
name: Credit a done-claim only with a harness-recorded passing run
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
Credit a done-claim only with a passing allowlisted test run recorded in the harness transcript; backgrounded, timed-out or reinterpreted results earn nothing, and any file edit after the run cancels its credit.

## Sources
- sources/repos/PrimeFoldTools__Andon.md: hooks/claim_check_hook.py evidence mode; an earlier shell parser kept disagreeing with the shell, so only an allowlisted command grammar is accepted

## History
- 2026-11-17 b102: created from the Andon repo study
