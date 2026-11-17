---
name: "Schema-check every RPC event line; process close ends the run"
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
When driving an agent over RPC, validate each output event line against a schema and drop lines that fail; treat the process close as the only lifecycle signal, since also trusting a stream end event once caused double cleanup.

## Sources
- notes/items/gh-tiann-hapi.md: cli/src/pi/piTransport.ts with Zod; the double-cleanup bug is recorded in a code comment

## History
- 2026-11-17 b69: created from HAPI
