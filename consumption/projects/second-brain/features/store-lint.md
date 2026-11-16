---
type: feature
name: "Store rules checked by code"
project: second-brain
status: built
implemented_in: ["scripts/lint.py", "scripts/store.py"]
governed_by:
  - {concept: deterministic-baseline-first, status: met, how: "Caps, layer leaks, references and append-only are checked in code, not by a model.", check: "scripts/lint.py"}
  - {concept: enforce-advice-at-action-points, status: met, how: "The check runs after every source, before the next one, and must end clean.", check: "agent final report (lint rounds)"}
  - {concept: feedback-names-the-failure, status: met, how: "Each error names the file, the rule and the fix.", check: "scripts/lint.py"}
  - {concept: append-only-memory, status: met, how: "History lines and log.jsonl are compared with git HEAD; edits and deletions fail.", check: "scripts/lint.py"}
  - {concept: agent-writable-state-is-attack-surface, status: partial, how: "Agent writes are limited to store paths, but the orchestrator's own writes are not checked.", check: "./sb lint --agent"}
---
One parser and one checker for every store rule; it names each failure and fails the run. The ingest agent runs it after every source.

## Gaps
- agent-writable-state-is-attack-surface: Agent writes are limited to store paths, but the orchestrator's own writes are not checked.

## History
- 2026-11-16 s2: created from the process audit
