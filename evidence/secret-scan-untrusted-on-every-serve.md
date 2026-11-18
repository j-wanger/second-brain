---
name: Secret-scan content from untrusted paths each time it is served
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Flag files attached from an untrusted path when they are registered, and scan them for secrets every time their content is served to the agent, not once when the context is built.

## Sources
- sources/repos/yamadashy__repomix.md: src/mcp/tools/readRepomixOutputTool.ts (unmeasured)

## History
- 2026-11-18 b164: created from the Repomix repo study
