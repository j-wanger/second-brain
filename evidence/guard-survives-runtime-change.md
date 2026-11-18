---
name: "A guard moved to another agent runtime can fail open silently"
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
A guard written for one agent runtime can fail open silently under another whose hook events, tool names and payload fields differ. Do not count on hook and tool names matching.

## Sources
- notes/items/learn-chatgpt-com-docs-hooks.md: checked against a second runtime's hook source, a project's Stop and question guards would never fire and only one guard would carry over, failing open (inferred, not run)
- sources/repos/cyrusagents__cyrus.md: tool permissions are translated per runtime (Bash to Shell, tool-server names) and synced before each run; unmapped tool events from one runtime once hid file edits (unmeasured)
- sources/repos/kornysietsma__tool-gate-hook.md: keep the hook payload as a raw JSON value addressed by field path, since a fixed struct drops new fields and breaks when agents change what they send (unmeasured)

## History
- 2026-11-18 c: demoted from idea guard-survives-runtime-change: Fails (4): a guard that 'can fail open silently under another' runtime is a well-formed setting with no effect; 'check a setting by the behaviour it changes' already decides that the guard is tested per runtime.
