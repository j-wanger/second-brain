---
name: Tools as system-prompt text for models without tool calling
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
For a model without native tool calling, render the tool definitions into a tagged block of the system message with an example definition and call, and parse tool calls back out of its text.

## Sources
- sources/repos/continuedev__continue.md: core/tools/systemMessageTools/buildToolsSystemMessage.ts, tag tool_use_instructions; unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
