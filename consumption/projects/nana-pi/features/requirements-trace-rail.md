---
type: feature
name: "A requirements ledger, trace check and code map hold the code to its claims"
project: nana-pi
status: built
implemented_in: ["REQUIREMENTS.md", "scripts/requirements-trace.mjs", "scripts/requirements-tree.mjs", "scripts/code-map.mjs", "scripts/code-map-launch.mjs", "scripts/readme-check.mjs", "scripts/known-bugs.mjs"]
governed_by:
  - {concept: behaviour-coverage-against-intent, status: partial, how: "The trace check fails when a row's status disagrees with the req: markers in tests, but a marker only claims coverage; nothing checks that the marked test validates the row.", check: "packages/nana-pack/tests/requirements-trace.test.mjs"}
  - {concept: hand-notes-hold-what-rarely-changes, status: met, how: "readme-check holds every command, path, flag and script name the READMEs state against the repository, and the code map is generated from module headers.", check: "packages/nana-pack/tests/readme-check.test.mjs"}
  - {concept: parallel-tasks-collide-in-shared-files, status: met, how: "docs/code-map.md and the requirements tree are optional ignored local files; --check renders them in memory and never reads a local copy.", check: "packages/nana-pack/tests/code-map.test.mjs"}
  - {concept: tool-output-states-its-limits, status: met, how: "map impact lists unresolved launch lines as always-run blind reach rather than guessing a basename, and the artifact block explains its no-import-path marks.", check: "packages/nana-pack/tests/code-map-launch.test.mjs"}
  - {concept: thresholds-need-provenance, status: met, how: "Part G requires each tunable defined once in a declared config surface with its provenance and no inline literals, and map check validates the six-tag module headers.", check: "packages/nana-pack/tests/code-map.test.mjs"}
---
New behaviour starts as a numbered REQUIREMENTS.md row, then req:-marked tests, then code; trace, tree, code map and README checks run in the suite and check:lane, and map impact gives a change's blast radius.

## Gaps
- behaviour-coverage-against-intent: the rail checks that markers exist, not that tests exercise the behaviour.

## History
- 2026-11-18: created from the nana-pi capability model
