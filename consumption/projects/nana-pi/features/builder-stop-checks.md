---
type: feature
name: "Project lane checks run when a build ends and separate failures already on the base"
project: nana-pi
status: built
implemented_in: ["scripts/check-lane.mjs", "packages/nana-pack/lib/lane-checks.mjs", "packages/nana-pack/bin/pi-worker.mjs"]
governed_by:
  - {concept: enforce-advice-at-action-points, status: met, how: "After the builder exits, pi-worker runs the project's check:lane, refuses an uncommitted tree, and reports the result before the seat verifies.", check: "packages/nana-pack/tests/lane-checks.test.mjs"}
  - {concept: tell-agent-pre-existing-failures, status: partial, how: "A failing check is re-run on a detached checkout of the build's starting commit and reported red-on-base, but this reaches the seat after the build, not the builder before it starts.", check: "packages/nana-pack/tests/lane-checks.test.mjs"}
  - {concept: feedback-names-the-failure, status: met, how: "check-lane stops at the first failing check and names it, and the output tail is relayed line by line.", check: "packages/nana-pack/tests/lane-checks.test.mjs"}
  - {concept: bind-check-to-hash, status: met, how: "A pass is reused only when a content key over the working tree (untracked files included), main, the merge base, Node version and the check script is unchanged.", check: "scripts/check-lane.mjs"}
  - {concept: record-why-each-instruction-exists, status: met, how: "Each entry in the ordered check list carries a comment naming the lane round whose loss added it.", check: "scripts/check-lane.mjs"}
  - {concept: grader-surfaces-uncertainty, status: met, how: "Results distinguish pass, fail, error, uncommitted, stopped and red-on-base, so a crash or unreadable status is never read as a pass.", check: "packages/nana-pack/tests/lane-checks.test.mjs"}
---
When a build ends, pi-worker runs the project's check:lane (requirements, map, README and changed tests) and, on a failure, reruns it on the starting commit to tell a new failure from an old one.

## Gaps
- tell-agent-pre-existing-failures: the builder starts without knowing which checks already fail on its base.

## History
- 2026-11-18: created from the nana-pi capability model
