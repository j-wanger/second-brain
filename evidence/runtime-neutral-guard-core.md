---
status: dropped
dropped_why: "verifier b85, log 12889: a runtime-neutral decision core with per-runtime adapters is an architecture for porting guards, not a deterministic check of the configuration; no idea covers porting a guard across agent runtimes (store_gap)"
name: Keep a guard's decision core runtime-neutral, with one adapter per runtime
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
To run a guard under a second agent runtime, keep its decision logic runtime-neutral and write a thin adapter per runtime that maps tool names, input shapes and environment, rather than relying on shared hook event names.

## Sources
- notes/items/learn-chatgpt-com-docs-hooks.md: the note's lesson from checking real guards against Codex's hook source (inferred, not run)

## History
- 2026-11-17 b85: created from the Codex hooks study
- 2026-11-17 f-b85: dropped (verifier b85, log 12889): an architecture for porting guards does not carry out check-agent-config-in-code; test-model-output-readers-with-real-shapes (the verifier's example) is about testing code that reads model output, not hook payload adapters, so no idea fits, and lint allows no unattached technique
