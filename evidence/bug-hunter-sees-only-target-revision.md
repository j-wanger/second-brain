---
name: A bug-hunting test generator sees only the target revision, and its minimizer only deletes
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Give a model hunting bugs with generated tests only the target revision: no issue or PR text, diffs, labels or comparison source. Its minimizer may only delete statements from a failing test, never rewrite imports, mocks, inputs or the oracle.

## Sources
- sources/repos/yifanxiong272__harnesstester_artifact.md: target_probe_plan_prompt.md and target_probe_minimize_prompt.md; prompt rules, not enforced by a boundary (unmeasured)

## History
- 2026-11-18 b164: created from the HarnessTester artifact repo
