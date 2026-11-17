---
name: A larger, correct context file made one agent time out in automation
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
After a fix grew a repository map pasted into the prompt from 32KB to 58KB, one coding agent timed out past 1200s in the automated harness, though a manual run finished in 140s; the cause was never found.

## Sources
- sources/repos/Greenfuze__Spade.md: STATUS.md; one repository, one agent; harness cause left unsolved

## History
- 2026-11-17 b94: created from the Spade repo note
