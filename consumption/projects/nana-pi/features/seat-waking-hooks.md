---
type: feature
name: "Claude Code hooks keep the seat awake while lanes are open"
project: nana-pi
status: built
implemented_in: ["packages/nana-setup/claude/hooks/nana-waking.mjs", "packages/nana-pack/lib/waking-guards.mjs", "packages/nana-pack/lib/open-lanes.mjs", "packages/nana-pack/lib/waking-config.mjs"]
governed_by:
  - {concept: turn-end-is-not-work-end, status: met, how: "Stop blocks a seat turn while open lanes exist and no recurring wake firing at least every 30 minutes is armed, and lane launches must be their own background call so their exit wakes the seat.", check: "packages/nana-setup/tests/waking-stop.test.mjs"}
  - {concept: finish-unblocked-work-before-asking, status: met, how: "With open lanes and 15 minutes of owner silence, a blocking AskUserQuestion is denied and the seat is told to state a default and act on it.", check: "packages/nana-setup/tests/waking-question.test.mjs"}
  - {concept: consent-names-the-dangerous-step, status: partial, how: "The denial says a default never authorizes deleting, overwriting or acting outside the folder, but nothing checks what the seat then does.", check: "none"}
  - {concept: guard-fails-closed, status: gap, how: "Consciously rejected: the hooks are advisory, and every error, unreadable transcript or missing field exits 0 with no output, so a broken hook lets the seat stop.", check: "none"}
---
nana-waking hooks in nana-pi's Claude Code settings find open lanes from build and land records, block a stop without an armed wake, and deny detached lane launches and away-owner blocking questions.

## Gaps
- consent-names-the-dangerous-step: the limit on what a default authorizes is text only.
- guard-fails-closed: fail-open by design; a silent hook failure is invisible.

## History
- 2026-11-18: created from the nana-pi capability model
