---
type: feature
name: "A roster reviewer judges each tip from an immutable checkout"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/bin/pi-review.mjs", "packages/nana-pack/bin/claude-review.mjs", "packages/nana-pack/bin/review-round.mjs", "packages/nana-pack/lib/review-run.mjs", "packages/nana-pack/prompts/review-standard.md", "packages/nana-pack/lib/roster-roles.mjs"]
governed_by:
  - {concept: independent-verifier, status: partial, how: "The reviewer is a separate session the builder never sees, and the seat guide asks for a different model lineage, but launchers warn of shared lineage only for adversary and planner, and nothing measures how often reviews pass wrong work.", check: "none"}
  - {concept: bind-check-to-hash, status: met, how: "Admission refuses a tree with uncommitted paths, a round is one HEAD commit, and the reviewer runs in a detached checkout of that revision.", check: "packages/nana-pack/tests/immutable-review.test.mjs"}
  - {concept: diff-only-review-misses-outside-knowledge, status: met, how: "The reviewer gets the brief's intent, the whole checkout and the feature's known-bug section, not only a diff.", check: "packages/nana-pack/tests/claude-review.test.mjs"}
  - {concept: scope-model-reviewer-to-narrow-checks, status: partial, how: "The review standard limits MUST to named cases (missing must-meet test, broken main use, named harms with a realistic input) and sends the rest to SHOULD or NOTE, but the request is still an open review.", check: "packages/nana-pack/tests/review-standard.test.mjs"}
  - {concept: answers-code-reads-go-through-typed-tools, status: gap, how: "The verdict is parsed from the last text line (VERDICT: LAND or SEND-BACK) with look-alike folds and an unread-verdict record, not taken through a typed tool call.", check: "packages/nana-pack/tests/review-ledger-verdicts.test.mjs"}
  - {concept: grader-surfaces-uncertainty, status: partial, how: "An unreadable verdict is recorded unverified and cannot land, but the reviewer has no unclear verdict of its own; it must choose LAND or SEND-BACK.", check: "packages/nana-pack/tests/review-ledger-verdicts.test.mjs"}
---
pi-review or claude-review admits a round in a user-scope ledger, checks out the revision, adds the review standard and known bugs, runs the reviewer under the watchdog, and records its verdict for nana-land.

## Gaps
- independent-verifier: the builder and reviewer lineage rule is text; no labelled set measures the reviewer's pass-wrong rate.
- scope-model-reviewer-to-narrow-checks: no list of named checks per lane; the reviewer reviews everything under one standard.
- answers-code-reads-go-through-typed-tools: verdicts are parsed from free text.
- grader-surfaces-uncertainty: no unclear outcome for a reviewer whose evidence does not settle the change.

## History
- 2026-11-18: created from the nana-pi capability model
