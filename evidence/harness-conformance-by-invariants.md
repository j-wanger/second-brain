---
name: "Check each harness against named invariants after a chaos kill"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run each harness through a basic and a recovered scenario with scripted models and no credentials, kill it inside a tool that must not replay, recover in a second process, and judge the output against named invariants returned as data.

## Sources
- notes/items/gh-vercel-labs-durable-harness.md: packages/cli-check, ten invariants in src/invariants.ts

## History
- 2026-11-17 b69: created from vercel-labs/durable-harness
