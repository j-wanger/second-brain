---
type: feature
name: "Session start injects the objective, frontier, rulings and writing rule"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/extensions/nana-objective.ts", "packages/nana-pack/extensions/nana-frontier-summary.ts", "packages/nana-pack/extensions/nana-rulings.ts", "packages/nana-pack/extensions/nana-writing.ts", "packages/nana-pack/lib/objective.ts", "packages/nana-pack/lib/frontier-summary.mjs", "packages/nana-setup/claude/hooks/nana-objective.mjs"]
governed_by:
  - {concept: keep-loaded-context-small, status: met, how: "The frontier block carries only Next titles, blocking titles, ask counts and a checker summary under a 4,000-character cap, and points to HANDOFF.md for the rest.", check: "packages/nana-pack/tests/frontier-golden.test.mjs"}
  - {concept: content-keeps-its-trust-tier, status: met, how: "The objective block is bounded, marker-derived intent, never raw file instructions, and launcher-role children get no objective or frontier at all.", check: "packages/nana-pack/tests/objective-injection.test.mjs"}
  - {concept: thresholds-need-provenance, status: met, how: "Read windows and budgets are sealed contract values citing their source, such as pi 1.0.2's read-tool byte and line limits checked on 2026-10-21.", check: "packages/nana-pack/lib/frontier-config.mjs"}
  - {concept: state-precedence-between-instruction-files, status: partial, how: "planner.md lists five instruction sources in winning order, but the seat's injected rulings, guide, soul and project AGENTS.md carry no stated order.", check: "packages/nana-pack/tests/planner-prompt.test.mjs"}
  - {concept: check-own-instructions-current, status: partial, how: "The rulings extension compares installed rulings with the shipped source and adds stale-install guidance, but the session runs on rather than stopping.", check: "packages/nana-pack/tests/rulings.test.mjs"}
---
At session start, pi extensions or Claude Code hooks add the owner's objective and priority, the bounded HANDOFF frontier with open asks, the standing rulings and seat guide, and the writing rule.

## Gaps
- state-precedence-between-instruction-files: precedence is stated only for planner children.
- check-own-instructions-current: a stale install is reported, not refused.

## History
- 2026-11-18: created from the nana-pi capability model
- 2026-11-22 r: re-checked after consolidation moved this verdict to keep-loaded-context-small, and against counter-evidence small-index-runs-created-more-ideas: the frontier block points to the full record, so the cost shown there does not apply; the 4,000-character cap is checked in code; back to met as before consolidation
