---
name: Have the action return what the agent would forget to ask for
aliases: [no decision to forget, result in the action's reply]
kind: principle
parent: null
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: durable-writes-run-by-the-harness, type: overlaps, why: "shared: a step left to the model's choice can go missing; differs: that one moves a write to the harness, this one puts a needed observation in the action's own result"}
  - {to: pull-status-not-pushed-nudges, type: contrasts, why: "there a status tool the agent pulled beat pushed reminders; here a needed observation is pushed in every result because the model skips the call"}
---
A step the model must remember to take, or a tool it must decide to call, is skipped under pressure. Make the action return the needed information itself, such as the resulting screen, so there is no decision to forget.

## Implementations
- sources/repos/google__gvisor.md: gVisor's desktop MCP server returns a screenshot and an OCR list of on-screen text with coordinates from every action, because the model stopped taking screenshots and guessed coordinates rather than call find_text (unmeasured)
- sources/repos/humanlayer__humanlayer.md: a post-tool hook on each skill call injects which skill to suggest next for the task's workflow type and worktree timing, so the agent need not recall the route (unmeasured)

## History
- 2026-11-17 b129: created from the gVisor repo study; no idea stated that needed observations belong in the action's result rather than a separate call
- 2026-11-17 b131: Implementations line from the HumanLayer monorepo study
