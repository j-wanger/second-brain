---
type: feature
name: "Each lane builds in its own worktree and branch under locks"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/bin/pi-worker.mjs", "packages/nana-pack/lib/lane-lock.mjs", "scripts/test-locked.mjs", "packages/nana-pack/bin/nana-roster.mjs", "packages/nana-setup/claude/rules/nana-seat.md"]
governed_by:
  - {concept: agent-per-working-copy, status: met, how: "Launch refuses unless cwd is the root of a linked worktree on branch feat/<lane>, and re-validates root, git dir and branch before each attempt.", check: "packages/nana-pack/tests/linked-launch.test.mjs"}
  - {concept: single-writer-agents, status: met, how: "A lane lock in the worktree's git dir admits one builder per worktree, reviewers read a detached checkout, and the seat sends findings back instead of fixing the build.", check: "packages/nana-pack/tests/worker-lane.test.mjs"}
  - {concept: parallel-tasks-collide-in-shared-files, status: partial, how: "The seat guide serializes lanes sharing AGENTS.md, REQUIREMENTS.md, the seat guide, the shared working section or code-map.config.json, but only as text the seat follows.", check: "none"}
  - {concept: cap-parallel-agents-at-the-constraint, status: partial, how: "The roster's lanes line caps building lanes per machine (plus two in planning), and test-locked serializes full suites, but the cap is a set number held by seat text, not derived from the scarcest constraint.", check: "packages/nana-pack/tests/nana-roster.test.mjs"}
---
Every lane lives at ~/<repo>-wt/<lane> on feat/<lane> from main; pi-worker checks that layout and takes a lane lock, full local suites take one machine-wide lock through test-locked, and the roster's lanes line bounds how many lanes build at once.

## Gaps
- parallel-tasks-collide-in-shared-files: serialization of lanes touching shared files is not checked by any tool.
- cap-parallel-agents-at-the-constraint: no launcher refuses a build past the lanes limit; the limit is not measured against reviewer or CI capacity.

## History
- 2026-11-18: created from the nana-pi capability model
- 2026-11-22 r: re-checked against counter-evidence parallel-writers-built-a-compiler: one builder per worktree is the guard that evidence says parallel writers lack; met stands
