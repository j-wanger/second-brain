---
name: A bare tool name collided with a chat template's channel name
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
A tool named plan made a 20B local model whose chat template has a plan channel emit that channel syntax inside tool-call JSON, giving malformed calls and server 500 errors; suffixed names fixed it.

## Sources
- sources/repos/eous__turnstone-memory.md: one model, one observed incident, no rate

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
