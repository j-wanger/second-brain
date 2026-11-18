---
type: feature
name: "Fix lane applies verifier judgments"
project: second-brain
status: built
implemented_in: ["FIX.md", "scripts/batch.py", "scripts/workflows/lanes-ingest.js"]
governed_by:
  - {concept: self-correction-needs-external-signal, status: partial, how: "Fixes are driven by verifier verdicts, not the resolver's own view; but those are same-model labels, measured only once.", check: "./sb batch vcount b165"}
  - {concept: own-unchecked-output-compounds, status: met, how: "The fixer's commit is judged by two verifiers the next round, as fix-<B>, before its changes are built on unchecked.", check: "./sb batch vcount fix-b163"}
  - {concept: content-keeps-its-trust-tier, status: partial, how: "FIX.md tells the fixer to make the change should_be names if the source supports it: verifier text is acted on as an instruction, not labelled as data.", check: "none"}
  - {concept: ask-before-acting-when-ambiguous, status: partial, how: "Unclear verdicts are left alone and listed as unclear_for_owner in rounds.jsonl, but never put to the owner.", check: "none"}
  - {concept: completeness-query-before-work, status: gap, how: "No query lists wrong or missed rows without an f-<B> line, so a skipped fix is found only by the next verifier.", check: "none"}
---
One fixer per round, in its own worktree, applies every wrong and missed verdict and promotes accepted hubs, files signed-text changes as proposals, leaves unclears alone, and must end with clean lint.

## Gaps
- self-correction-needs-external-signal: the outside signal is a same-model verifier.
- content-keeps-its-trust-tier: should_be is treated as an instruction.
- ask-before-acting-when-ambiguous: unclears are recorded, never asked.
- completeness-query-before-work: no zero-result check that every wrong verdict was applied.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
