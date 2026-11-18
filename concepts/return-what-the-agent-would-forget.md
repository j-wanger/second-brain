---
name: Have the action return what the agent would forget to ask for
aliases: [no decision to forget, result in the action's reply]
kind: principle
parent: enforce-advice-at-action-points
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: durable-writes-run-by-the-harness, type: overlaps, why: "shared: a step left to the model's choice can go missing; differs: that one moves a write to the harness, this one puts a needed observation in the action's own result"}
  - {to: pull-status-not-pushed-nudges, type: contrasts, why: "there a status tool the agent pulled beat pushed reminders; here a needed observation is pushed in every result because the model skips the call"}
status: dropped
demoted_to: return-what-the-agent-would-forget
---
Applied to observations the agent must remember to request: make each action return the needed observation itself, such as the resulting screen, so there is no call to forget.

## Implementations
- sources/repos/google__gvisor.md: gVisor's desktop MCP server returns a screenshot and an OCR list of on-screen text with coordinates from every action, because the model stopped taking screenshots and guessed coordinates rather than call find_text (unmeasured)
- sources/repos/humanlayer__humanlayer.md: a post-tool hook on each skill call injects which skill to suggest next for the task's workflow type and worktree timing, so the agent need not recall the route (unmeasured)

## History
- 2026-11-17 b129: created from the gVisor repo study; no idea stated that needed observations belong in the action's result rather than a separate call
- 2026-11-17 b131: Implementations line from the HumanLayer monorepo study
- 2026-11-17 f-b129: made a child of enforce-advice-at-action-points (verifier b129, log 17919): a rule the agent must remember is not followed is that idea's failure; statement now says only what this adds, the action returning the observation
- 2026-11-18 c: demoted to technique return-what-the-agent-would-forget on tool-interface-is-context: "Make each action return the needed observation itself, such as the resulting screen" is a specific way to carry out tool-interface-is-context's rule that a tool's "output ... [is] context the agent reads" and is designed for the agent; its listed parent enforce-advice-at-action-points concerns corrections, not tool output.
