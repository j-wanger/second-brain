---
name: A guard moved to another agent runtime can fail open silently
aliases: [hook payloads differ across runtimes, runtime-neutral guard]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: check-a-setting-by-its-effect, type: overlaps, why: "shared: agent runtimes differ under one wrapper; differs: that idea is a test session covering every primitive, this one is about guards failing open"}
status: dropped
demoted_to: guard-survives-runtime-change
---
A guard written for one agent runtime can fail open silently under another whose hook events, tool names and payload fields differ. Do not count on hook and tool names matching.

## Implementations
- notes/items/learn-chatgpt-com-docs-hooks.md: checked against a second runtime's hook source, a project's Stop and question guards would never fire and only one guard would carry over, failing open (inferred, not run)
- sources/repos/cyrusagents__cyrus.md: tool permissions are translated per runtime (Bash to Shell, tool-server names) and synced before each run; unmapped tool events from one runtime once hid file edits (unmeasured)
- sources/repos/kornysietsma__tool-gate-hook.md: keep the hook payload as a raw JSON value addressed by field path, since a fixed struct drops new fields and breaks when agents change what they send (unmeasured)

## History
- 2026-11-17 f-fix-b87: created (verifier fix-b87, log 13483): f-b85 dropped runtime-neutral-guard-core on a 'no idea covers keeping a guard working across agent runtimes' store_gap, which PROCESS resolves as new; the technique restored and attached here
- 2026-11-17 b102: refined with the siftwise repo study; statement unchanged
- 2026-11-17 f-b102: siftwise line removed: plain tool schemas involve no guard and no fail-open; moved to tool-interface-is-context (verifier b102, log 14693); statement unchanged
- 2026-11-17 b110: injected-context-missed-subagents (evidence+) and steering-file-self-load-fallback (technique) attached from the operator-memory repo study; statement unchanged
- 2026-11-17 b121: Implementations line from the Cyrus repo study; statement unchanged
- 2026-11-17 b125: sandbox-globals-against-allowlist (technique) attached from the fallow repo study; statement unchanged
- 2026-11-17 b133: hook-guards-absent-on-other-clis (evidence+) attached from the config-drift-checker repo study; statement unchanged
- 2026-11-18 b136: refined with the tool-gate-hook repo study; statement unchanged
- 2026-11-18 b156: scripted-flow-over-agent-primitives (technique) attached from the Happy repo study; statement unchanged
- 2026-11-18 f-b156: verifier b156 (log 20824): scripted-flow-over-agent-primitives detached and dropped; it became the new idea run-each-runtime-through-one-scripted-session, linked here by overlaps; statement unchanged
- 2026-11-18 c: demoted to technique guard-survives-runtime-change on check-a-setting-by-its-effect: Fails (4): a guard that 'can fail open silently under another' runtime is a well-formed setting with no effect; 'check a setting by the behaviour it changes' already decides that the guard is tested per runtime.
