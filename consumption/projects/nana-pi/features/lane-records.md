---
type: feature
name: "Build, land, suite and review records are kept outside the lane worktree"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/lib/build-records.mjs", "packages/nana-pack/lib/land-records.mjs", "packages/nana-pack/lib/suite-records.mjs", "packages/nana-pack/lib/record-ledger.mjs", "packages/nana-pack/bin/review-round.mjs", "packages/nana-pack/lib/context-load-log.mjs"]
governed_by:
  - {concept: durable-writes-run-by-the-harness, status: met, how: "Build start and end, land attempt and review round records are appended by pi-worker, the lane watcher, nana-land and the review launchers, never by a model's tool call.", check: "packages/nana-pack/tests/build-records.test.mjs"}
  - {concept: records-out-of-the-agents-reach, status: partial, how: "Records live in the clone's shared git folder, the user-scope pi agent folder and ~/nana-records rather than the worktree, but a builder's unsandboxed Bash can still reach all three.", check: "none"}
  - {concept: bound-durable-records, status: met, how: "Ledgers are one JSON line per event read under 32 MB caps, land reasons are capped at 16 KB, and the review audit log rotates past its limit while the tally never does.", check: "packages/nana-pack/tests/land-records.test.mjs"}
  - {concept: record-harness-version, status: partial, how: "Each build start records slot, provider, model and thinking level, but not the pack or prompt version the builder ran under.", check: "packages/nana-pack/tests/build-records.test.mjs"}
  - {concept: cost-beside-accuracy, status: partial, how: "Build lines report minutes, tokens and cost per build from matched sessions, and land records CI wait time, but nothing sets cost beside review or land outcomes.", check: "packages/nana-pack/tests/build-records.test.mjs"}
---
Builds, land attempts, suite runs and review rounds append versioned records to ledgers shared by the clone's worktrees; the seat files briefs, review texts and CI excerpts under ~/nana-records/<project>/<lane>/.

## Gaps
- records-out-of-the-agents-reach: no write boundary keeps builders out of the ledgers.
- record-harness-version: records name the model but not the harness version.
- cost-beside-accuracy: cost is reported per build but not compared with outcomes.

## History
- 2026-11-18: created from the nana-pi capability model
