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
  - {concept: grade-by-world-evidence, status: partial, how: "A fix still counts as done when the code or brief changes; measure --compare can now show whether the failure it targeted fell on like batches, and did so for the b51 cap changes (support errors 9% to 3%, check-rule-change-windows).", check: "./sb measure --compare PROCESS.md"}
  - {concept: compare-like-windows, status: partial, how: "./sb measure --compare FILE compares the wrong-verdict rate, by failure kind, on up to 8 like batches (same source type and verifier mode) before and after each recorded change to FILE, with Wilson intervals and a Newcombe interval on the difference (check-rule-change-windows: the cap changes at b51 cut support errors 9% to 3%; the b95 changes showed no effect).", check: "./sb measure --compare PROCESS.md"}
---
The process is periodically audited against the signed-off ideas; each gap names the idea it violates and a fix, ranked by cost of error. Round diagnoses are recorded so audits can read them.

## Gaps
- verbal-reflection-on-failure: diagnoses are stored but never fed to the next resolver.
- self-correction-needs-external-signal: rule changes are made by hand and never tested against the batch that prompted them.
- grade-by-world-evidence: no fix is required to show its effect before it counts as done.
- compare-like-windows: run by hand after the fact; a brief change does not trigger the comparison, and consecutive windows still move with source order and store size.

## Wanted demoted ideas
- judge-a-change-by-its-measured-effect (technique on grade-by-world-evidence): it decides when an audit fix counts as done, only once a measure that can see the failure shows it fell.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-22 r: compare-like-windows gap to partial: measure --compare, first results in check-rule-change-windows
- 2026-11-22 r: grade-by-world-evidence: first measured effect of a fix recorded; stays partial
