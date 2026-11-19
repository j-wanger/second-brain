---
type: feature
name: "Store rules checked by code"
project: second-brain
status: built
implemented_in: ["scripts/lint.py", "scripts/store.py"]
governed_by:
  - {concept: deterministic-baseline-first, status: met, how: "Caps, layer leaks, references, merge damage, sign-off, quotes, numbers, features and append-only are checked in code, not by a model.", check: "./sb lint"}
  - {concept: enforce-advice-at-action-points, status: met, how: "The resolver runs lint --agent after every source and must end clean; a lane closed with errors gets a repair agent and is refused at merge.", check: "./sb lint --agent"}
  - {concept: feedback-names-the-failure, status: met, how: "Each error names the file, the rule and the fix.", check: "scripts/lint.py"}
  - {concept: append-only-memory, status: partial, how: "History lines and log.jsonl are compared with git HEAD; edits and deletions fail. Implementations and Sources lines are not protected.", check: "scripts/lint.py"}
  - {concept: agent-writable-state-is-attack-surface, status: partial, how: "lint --agent limits agent writes to store paths and forbids adding cap_exempt; lane close runs lint without --agent, and the orchestrator's own writes are not checked.", check: "./sb lint --agent"}
  - {concept: tests-own-their-data, status: partial, how: "20 cases on a clone of the store: 14 rule-breaking changes lint must catch and 6 legitimate edits it must pass. Run by hand; nothing forces a run when lint changes.", check: "scripts/lint_selftest.py"}
---
One parser and one checker for every store rule; it names each failure and fails the run. Resolvers run it after every source; close, merge and fix run it by code.

## Gaps
- append-only-memory: Implementations and Sources lines can be rewritten in place.
- agent-writable-state-is-attack-surface: Agent writes are limited to store paths, but the orchestrator's own writes are not checked.
- tests-own-their-data: the selftest is run by hand, not on every change to lint.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: merge-damage, feature and number checks; tests-own-their-data added as a gap
- 2026-11-18 r2: lint_selftest added; partial until it runs on every lint change
