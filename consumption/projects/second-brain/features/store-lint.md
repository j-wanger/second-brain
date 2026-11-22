---
type: feature
name: "Store rules checked by code"
project: second-brain
status: built
implemented_in: ["scripts/lint.py", "scripts/store.py", "scripts/rules.py", "scripts/lint_selftest.py"]
governed_by:
  - {concept: deterministic-baseline-first, status: met, how: "Caps, layer leaks, references, merge damage, sign-off, quotes, numbers, features, append-only, the R3 hold rule and the theme layer (every idea names one of 7 themes; each theme cites its signed ideas, never only through findings against them) are checked in code. Of four content rules written from verifier reports, three flagged mostly correct items (precision 0 to 0.10) and were withdrawn (check-content-rules).", check: "./sb lint"}
  - {concept: enforce-advice-at-action-points, status: met, how: "The resolver runs lint --agent after every source and must end clean; a lane closed with errors gets a repair agent and is refused at merge. R3, the one content rule that matched a real recurring error (10 of 20 sampled flags), is enforced where the item is written, as the hold action (check-content-rules).", check: "./sb lint --agent"}
  - {concept: feedback-names-the-failure, status: met, how: "Each error names the file, the rule and the fix.", check: "scripts/lint.py"}
  - {concept: append-only-memory, status: met, how: "History lines and log.jsonl are compared with git HEAD; edits and deletions fail. An Implementations or Sources line from a source that no new log line cites may not be changed or removed (error under --agent, warning on main), so an agent rewrites only the lines of the source it is processing.", check: "./sb lint_selftest"}
  - {concept: agent-writable-state-is-attack-surface, status: partial, how: "lint --agent limits agent writes to store paths and forbids adding cap_exempt; lane close runs lint without --agent, and the orchestrator's own writes are not checked.", check: "./sb lint --agent"}
  - {concept: tests-own-their-data, status: partial, how: "22 cases on a clone of the store: 15 rule-breaking changes lint must catch (including R3 and a technique attached to a technique) and 7 legitimate edits it must pass (including a hold line and a finding attached to a technique); 22 of 22 passed on 2026-11-18. Run by hand; nothing forces a run when lint changes.", check: "./sb lint_selftest"}
---
One parser and one checker for every store rule; it names each failure and fails the run. Resolvers run it after every source; close, merge and fix run it by code.

## Gaps
- agent-writable-state-is-attack-surface: Agent writes are limited to store paths, but the orchestrator's own writes are not checked.
- tests-own-their-data: the selftest is run by hand, not on every change to lint.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: merge-damage, feature and number checks; tests-own-their-data added as a gap
- 2026-11-18 r2: lint_selftest added; partial until it runs on every lint change
- 2026-11-18 r3: updated from today's runs and process changes (R3 hold enforced and R1/R2/R4 withdrawn per check-content-rules; theme checks; lint_selftest at 22 cases, still run by hand)
- 2026-11-22 r: append-only-memory partial to met: other sources' lines protected (selftest cases bad and good)
