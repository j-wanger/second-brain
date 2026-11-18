---
name: Give a code-execution tool its own deny layer
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Scan code submitted to a code-execution tool against a configured regex deny-list, and block irreversible downstream tool calls, such as repository deletion, by name at dispatch.

## Sources
- sources/repos/hyang0129__onlycodes.md: exec_server/interceptor.js and passthrough-config.json (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
