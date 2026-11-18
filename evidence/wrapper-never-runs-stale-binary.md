---
name: A build wrapper fails rather than run a stale binary
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A regression test checks that the agent build wrapper fails fast when the build step fails and never runs the previously built binary, so an agent cannot silently test old code.

## Sources
- sources/repos/wilsonzlin__fastrender.md: tools/test_cargo_agent_xtask_no_stale_binary.sh; unmeasured

## History
- 2026-11-18 b163: created from the FastRender repo study; a build failure cannot fall through to old code
