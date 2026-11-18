---
name: Keep a guard's decision core runtime-neutral, with one adapter per runtime
kind: technique
attached_to:
  - {to: guard-survives-runtime-change, as: technique}
---
To run a guard under a second agent runtime, keep its decision logic runtime-neutral and write a thin adapter per runtime that maps tool names, input shapes and environment, rather than relying on shared hook event names.

## Sources
- notes/items/learn-chatgpt-com-docs-hooks.md: the note's lesson from checking real guards against Codex's hook source (inferred, not run)
- sources/repos/evilmartians__lefthook.md: one lefthook.yml maps Claude, Codex, Cursor and Copilot lifecycle events to shared check jobs; install writes each provider's settings file, replaces only its own entries, and rejects references to undefined hooks

## History
- 2026-11-17 b85: created from the Codex hooks study
- 2026-11-17 f-b85: dropped (verifier b85, log 12889): an architecture for porting guards does not carry out check-agent-config-in-code; test-model-output-readers-with-real-shapes (the verifier's example) is about testing code that reads model output, not hook payload adapters, so no idea fits, and lint allows no unattached technique
- 2026-11-17 f-fix-b87: restored (verifier fix-b87, log 13483): attached as technique to the new idea guard-survives-runtime-change
- 2026-11-17 b124: Sources line from the lefthook repo study
