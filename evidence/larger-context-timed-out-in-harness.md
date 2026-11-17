---
name: A larger, correct context file made one agent time out in automation
status: dropped
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
After a fix grew a repository map pasted into the prompt from 32KB to 58KB, one coding agent timed out past 1200s in the automated harness, though a manual run finished in 140s; the cause was never found.

## Sources
- sources/repos/Greenfuze__Spade.md: STATUS.md; one repository, one agent; harness cause left unsolved

## History
- 2026-11-17 b94: created from the Spade repo note
- 2026-11-17 f-b94: dropped (verifier b94, log 13843): the same 58KB context finished in 140s by hand and the note puts the unsolved cause in the harness, so it does not show a larger loaded context caused the failure
