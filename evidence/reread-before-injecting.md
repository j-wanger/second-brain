---
name: "Re-read an agent's state before injecting text, and refuse if it is waiting on a decision"
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Just before writing text into an agent's session, re-read its state, and refuse while it waits on a permission dialog or for input, since a pasted Enter would answer the dialog.

## Sources
- notes/items/gh-orchestratorinc-agent-orchestrator.md: delivery guard in one orchestrator; read, not run
- sources/repos/Ark0N__Codeman.md: src/web/routes/approval-routes.ts re-captures the pane before a remote approval keystroke and refuses if the dialog is gone; a dialog read from agent-written text never steers a key (unmeasured)

## History
- 2026-11-16 b14: created from Agent Orchestrator
- 2026-11-17 b88: Sources line from the Codeman repo; statement unchanged
