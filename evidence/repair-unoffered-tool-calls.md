---
name: Rewrite unoffered tool calls before the next model call
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before the next model call, rewrite a provider-native tool call the harness never configured, which has no result, into an ordinary function tool call, so the message history stays valid.

## Sources
- sources/repos/Arize-ai__phoenix.md: a model-response hook; read in code, unmeasured

## History
- 2026-11-17 b88: created as an idea from the Phoenix repo; no idea covered calls to unoffered tools left in history
- 2026-11-17 f-b88: verifier b88 (log 13197): turned from an idea into a technique beside repair-request-before-each-call, which already repairs tool calls and missing results in the request before each model call; one implementation, unmeasured
