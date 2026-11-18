---
name: Per-run audits found about half of one batch's results tainted
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Per-run model audits found about 50% of one batch's baseline results tainted by harness or environment problems; in six, the agent read the leaked test patch with git diff.

## Sources
- sources/repos/hyang0129__onlycodes.md: AUDIT_ORCHESTRATION.md; one batch, one arm, one seed; subagent misclassifications corrected by hand

## History
- 2026-11-17 b131: created from the onlycodes repo study
