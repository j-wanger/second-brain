---
name: Send continue turns after a run ends on an output cut
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
After a run, if its last step ended on the output length limit or the repository is unmodified, send up to N continue turns with a recovery prompt: resume directly, no apology or recap, work in smaller pieces.

## Sources
- sources/repos/YangzeLiu__what-does-a-harness-buy.md: the cutoff-recovery transplant, the recovery prompt taken from another harness

## History
- 2026-11-17 b108: created from the harness-cost paper's data repo
