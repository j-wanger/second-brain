---
type: feature
name: "pi-worker launches one roster builder per lane brief"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/bin/pi-worker.mjs", "packages/nana-pack/bin/worker-config.mjs", "packages/nana-pack/prompts/builder-preamble.md", "packages/nana-pack/lib/credential-strip.mjs", "packages/nana-pack/lib/known-bug-digest.mjs"]
governed_by:
  - {concept: limits-outside-the-agent, status: met, how: "The launcher holds a 28,800-second ceiling (LANE_MAX_SECS) and the build's process group, which the builder cannot change.", check: "packages/nana-pack/tests/worker-lane.test.mjs"}
  - {concept: retry-only-on-the-cause, status: met, how: "Lane mode refuses --retries above zero because a retried worker repeats its mutations; only read-only reviews retry.", check: "packages/nana-pack/tests/worker-refusal.test.mjs"}
  - {concept: agent-inherits-ambient-capabilities, status: partial, how: "The child env strips git's credential dispatch and sets NANA_ROLE, but gh logins and keychains stay reachable and are barred only by the preamble.", check: "packages/nana-pack/tests/credential-strip.test.mjs"}
  - {concept: restraint-needs-a-missing-permission, status: partial, how: "Claude Code builders get only Read, Grep, Glob, Bash, Edit and Write, but never push, never edit HANDOFF.md and never touch issues are preamble text over a Bash that can do all three.", check: "packages/nana-pack/tests/worker-claude.test.mjs"}
  - {concept: delegation-never-raises-authority, status: partial, how: "Builders run in default permission mode without the Agent tool and the preamble bans model sessions and subagents; a pi builder's reach is not narrowed by the launcher.", check: "packages/nana-pack/tests/worker-claude.test.mjs"}
  - {concept: keep-loaded-context-small, status: met, how: "The builder gets the preamble, the brief and a known-bug digest selected by the brief's terms, not the whole known-bug file.", check: "packages/nana-pack/tests/builder-context.test.mjs"}
---
pi-worker resolves the roster builder, fills the builder preamble, adds the brief and a known-bug digest, seals a credential-stripped environment, records a build start, and runs the builder once under a ceiling.

## Gaps
- agent-inherits-ambient-capabilities: only git credential dispatch is removed; gh and stored logins remain in reach.
- restraint-needs-a-missing-permission: no-push, no-HANDOFF and no-issue rules are text; Bash keeps the permission.
- delegation-never-raises-authority: pi builders inherit the session's full tool set; nothing outside checks scope at the handoff.

## History
- 2026-11-18: created from the nana-pi capability model
- 2026-11-22 r: re-checked against counter-evidence small-index-runs-created-more-ideas (names-only index led resolvers to create more ideas): the builder gets a digest selected by the brief, not a names-only index; met stands
