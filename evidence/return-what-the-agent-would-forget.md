---
name: "Have the action return what the agent would forget to ask for"
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Make each action return the needed observation itself, such as the resulting screen, so there is no call to forget.

## Sources
- sources/repos/google__gvisor.md: gVisor's desktop MCP server returns a screenshot and an OCR list of on-screen text with coordinates from every action, because the model stopped taking screenshots and guessed coordinates rather than call find_text (unmeasured)
- sources/repos/humanlayer__humanlayer.md: a post-tool hook on each skill call injects which skill to suggest next for the task's workflow type and worktree timing, so the agent need not recall the route (unmeasured)

## History
- 2026-11-18 c: demoted from idea return-what-the-agent-would-forget: "Make each action return the needed observation itself, such as the resulting screen" is a specific way to carry out tool-interface-is-context's rule that a tool's "output ... [is] context the agent reads" and is designed for the agent; its listed parent enforce-advice-at-action-points concerns corrections, not tool output.
