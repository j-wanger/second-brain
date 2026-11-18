---
name: A bug-hunting test generator sees only the target revision, and its minimizer only deletes
status: dropped
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Give a model hunting bugs with generated tests only the target revision: no issue or PR text, diffs, labels or comparison source. Its minimizer may only delete statements from a failing test, never rewrite imports, mocks, inputs or the oracle.

## Sources
- sources/repos/yifanxiong272__harnesstester_artifact.md: target_probe_plan_prompt.md and target_probe_minimize_prompt.md; prompt rules, not enforced by a boundary (unmeasured)

## History
- 2026-11-18 b164: created from the HarnessTester artifact repo
- 2026-11-18 f-b164: dropped and split (verifier b164, log 21763): the bar on issue, PR, diff and label text is prompt-held, so it is an Implementations line on bound-eval-sandbox-by-information marked as the case to avoid; the delete-only minimizer rule is its own technique, minimizer-only-deletes-statements
