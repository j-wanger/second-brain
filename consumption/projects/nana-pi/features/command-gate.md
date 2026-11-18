---
type: feature
name: "Advisory gates check shell commands, protected paths and deletes"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/extensions/nana-gate.ts", "packages/nana-pack/lib/gate-shell.ts", "packages/nana-pack/lib/gate-paths.ts", "packages/nana-pack/lib/gate-rm-inside.ts", "packages/nana-pack/lib/pipe-guard.mjs", "packages/nana-setup/claude/hooks/nana-rm-guard.mjs"]
governed_by:
  - {concept: fixed-boundary-over-approvals, status: gap, how: "The gate asks Block or Allow once per hit and AGENTS.md leaves unattended enforcement to a container or sandbox layer that the toolkit does not ship.", check: "none"}
  - {concept: guard-fails-closed, status: met, how: "A failed policy load or command analysis blocks, headless hits block, and pi treats a tool_call handler error as a block.", check: "packages/nana-pack/tests/config-gate-fallback.test.mjs"}
  - {concept: agent-writable-state-is-attack-surface, status: met, how: "Gate policy and code-loading files sit on the floor as protected paths, and a config change mid-session can tighten the policy at once but loosens it only at the next session start.", check: "packages/nana-pack/tests/gate-self-protection.test.mjs"}
  - {concept: block-only-high-risk-actions, status: met, how: "Recursive rm of literal relative targets inside the working folder runs without approval, while deletes outside it and named dangerous forms ask.", check: "packages/nana-pack/tests/gate-rm-inside.test.mjs"}
  - {concept: check-a-setting-by-its-effect, status: partial, how: "pi sessions get nana-gate and the verifier-pipe guard; in Claude Code only the seat's subagents get the rm guard, and the seat and lane agents get neither.", check: "packages/nana-setup/tests/rm-guard.test.mjs"}
---
In pi, nana-gate checks every shell command and protected-path edit, asking or blocking headless; in Claude Code, nana-rm-guard denies outside-folder deletes by the seat's subagents.

## Gaps
- fixed-boundary-over-approvals: no filesystem or network boundary; the gate is advisory by load path.
- check-a-setting-by-its-effect: Claude Code seats and lanes run without the command gate.

## History
- 2026-11-18: created from the nana-pi capability model
