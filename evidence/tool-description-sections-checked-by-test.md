---
name: Give every tool description fixed sections and check them with a static test
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give every tool description the same fixed sections (when to use it, when not, what it returns, an example) and enforce them with a static test that scans every registered tool.

## Sources
- sources/repos/mksglu__context-mode.md: tests/core/server.test.ts and docs/adr/0002-tool-description-style.md; the policy also forbids some tokens; unmeasured

## History
- 2026-11-18 f-b142: created (verifier b142, log 19311): a specific way to carry out the idea, moved from an Implementations line on tool-interface-is-context
