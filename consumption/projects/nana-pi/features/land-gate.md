---
type: feature
name: "nana-land fast-forwards only reviewed, CI-green tips"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/bin/nana-land.mjs", "packages/nana-pack/lib/land-ci.mjs", "packages/nana-pack/lib/ci-wait.mjs", "packages/nana-pack/lib/main-ci.mjs", "packages/nana-pack/bin/nana-main-ci.mjs", ".github/workflows/ci.yml"]
governed_by:
  - {concept: bind-check-to-hash, status: met, how: "Land needs a verified version-2 LAND record at each reviewed SHA, refuses commits after it, any non-LAND record or a review in flight, and rechecks that tip and main did not move during the suite.", check: "packages/nana-pack/tests/land-merge.test.mjs"}
  - {concept: guard-fails-closed, status: met, how: "Unreadable or red CI and malformed run data refuse the land, and missing CI suite records fall back to running the full suite locally.", check: "packages/nana-pack/tests/land-ci-read.test.mjs"}
  - {concept: guard-the-boundary-out-of-reach, status: partial, how: "The refusal runs in code before the fast-forward, but the seat can still merge or push by hand; no branch protection holds it.", check: "packages/nana-pack/tests/land.test.mjs"}
  - {concept: merge-gate-placement-by-merge-rate, status: met, how: "Every land waits for its tip's CI before merging, and red main blocks lands except one naming the newest red run with --fixes-red.", check: "packages/nana-pack/tests/land-ci-edge.test.mjs"}
  - {concept: flaky-results-mislead-agents, status: partial, how: "The main CI check keeps per-file flake evidence and allows one rerun before it posts a scanned issue, but lane CI results reach the seat without a flake label.", check: "packages/nana-pack/tests/main-ci.test.mjs"}
  - {concept: pass-on-one-platform-not-another, status: partial, how: "Lanes wait for selected Windows tests and main runs the full Windows suite, while the Linux suite leg is non-blocking.", check: "packages/nana-pack/tests/ci-workflow.test.mjs"}
---
nana-land checks review records, judges the tip's CI and suite records or runs the suite, refuses while main is red, then fast-forwards main and records the attempt; nana-main-ci reports main after each land.

## Gaps
- guard-the-boundary-out-of-reach: the gate is a tool the seat chooses to run; a manual merge skips it.
- flaky-results-mislead-agents: flake evidence covers main only.
- pass-on-one-platform-not-another: Linux failures do not block a land or release.

## History
- 2026-11-18: created from the nana-pi capability model
