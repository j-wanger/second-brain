---
name: Silent tool calls save output to a file the model can open
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give each tool an optional silent flag: the full result is saved to a sandbox file and the model sees only a line naming that file. Never silence a failure, since its file is not written.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/runtime/tools.ts and toolResults.ts; the model sees "Output saved to /workspace/tool_calls/..." (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study; parser-excerpt-plus-saved-output keeps an excerpt, this one shows only a pointer and lets the agent choose silence per call
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): tool parameter sending output to a file
