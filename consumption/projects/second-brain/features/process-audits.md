---
type: feature
name: "Process audits against the store's own ideas"
project: second-brain
status: built
implemented_in: ["review/process-audit.md", "review/process-audit-2.md", "review/rounds.jsonl", "scripts/batch.py"]
governed_by:
  - {concept: error-analysis-before-evaluators, status: met, how: "Audits read verdicts, logs and diffs, group gaps by root cause, count them and rank by cost of error before any new check is built; each finding was rechecked by a skeptic.", check: "review/process-audit-2.md"}
  - {concept: keep-agent-operated-processes-as-code, status: met, how: "The process is files agents read and audits change: PROCESS, EXTRACT, VERIFY, FIX, CONSOLIDATE, lint and the workflow, hashed into each manifest.", check: "scripts/batch.py"}
  - {concept: verbal-reflection-on-failure, status: partial, how: "Each round records resolver reports, verifier diagnoses (what in PROCESS.md would have prevented them) and fix results in rounds.jsonl; no resolver is ever shown them.", check: "./sb batch record"}
  - {concept: self-correction-needs-external-signal, status: partial, how: "Audit findings change the briefs, lint and workflow by hand; no test shows a change helped on the batch that prompted it.", check: "none"}
  - {concept: grade-by-world-evidence, status: partial, how: "A fix counts as done when the code or brief changes, not when a measure shows the failure fell.", check: "none"}
  - {concept: compare-like-windows, status: gap, how: "No before and after comparison of a rule change on comparable batches.", check: "none"}
---
The process is periodically audited against the signed-off ideas; each gap names the idea it violates and a fix, ranked by cost of error. Round diagnoses are recorded so audits can read them.

## Gaps
- verbal-reflection-on-failure: diagnoses are stored but never fed to the next resolver.
- self-correction-needs-external-signal: rule changes are made by hand and never tested against the batch that prompted them.
- grade-by-world-evidence: fixes are counted by edits, not by measured effect.
- compare-like-windows: no before/after windows for any rule change.

## Wanted demoted ideas
- judge-a-change-by-its-measured-effect (technique on grade-by-world-evidence): it decides when an audit fix counts as done, only once a measure that can see the failure shows it fell.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
