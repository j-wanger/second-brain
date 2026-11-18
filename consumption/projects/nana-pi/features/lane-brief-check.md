---
type: feature
name: "The seat plans lanes and the launcher refuses an incomplete brief"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/prompts/planner.md", "packages/nana-pack/lib/brief-precedent.mjs", "packages/nana-setup/claude/rules/nana-seat.md"]
governed_by:
  - {concept: ask-before-acting-when-ambiguous, status: met, how: "For new capability without an agreed reading the planner returns two or three readings and at most three owner questions, each with a default and the cost of a wrong guess, and writes no plan.", check: "packages/nana-pack/tests/planner-prompt.test.mjs"}
  - {concept: agree-done-before-work, status: partial, how: "Every brief must carry a Validation line naming the run, its input and the exact result, and the launch refuses one without it; the reviewer does not agree to it before the build.", check: "packages/nana-pack/tests/brief-check.test.mjs"}
  - {concept: build-on-what-the-workspace-holds, status: met, how: "The Precedent section must name tracked paths checked against the worktree HEAD, and the builder must read them and import helpers rather than copy them.", check: "packages/nana-pack/tests/brief-check.test.mjs"}
  - {concept: review-checks-correctness-not-need, status: partial, how: "Purpose quotes the owner's agreed reading and a Serves line ties the lane to the objective, but plans get no review round and the Serves line declares rather than proves alignment.", check: "none"}
  - {concept: completeness-query-before-work, status: partial, how: "When a change alters a function's return or raise, the plan lists callers from a fresh search and map impact as its own Validation line; other many-site changes get no query.", check: "none"}
---
The seat writes a plan from planner.md and a lane brief; pi-worker refuses to launch when the brief's Precedent, Serves, Validation or Source entries are missing or name untracked paths.

## Gaps
- agree-done-before-work: the Validation line is written by the seat alone; the reviewer grades against the review standard, not against an agreed done.
- review-checks-correctness-not-need: no check of the premise beyond the owner's quoted words; plans are unreviewed by ruling (2026-10-17).
- completeness-query-before-work: only caller lists are required; no zero-result query for other spread changes.

## History
- 2026-11-18: created from the nana-pi capability model
