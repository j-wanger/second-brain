---
name: A cutoff-recovery transplant gave no significant gain at higher cost
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence-}
---
On 41 tasks picked by a post-hoc trigger (33 ended on an output cut), recovery turns moved mean reward from 0.5854 to 0.6341 (Wilcoxon p = 0.2891) at 1.301x input tokens; on rerun the cut recurred in 3 of 41.

## Sources
- sources/repos/YangzeLiu__what-does-a-harness-buy.md: one model and harness, 2 attempts per task; the authors call it a mechanism check, not a causal estimate

## History
- 2026-11-17 b108: created from the harness-cost paper's data repo
- 2026-11-17 f-b108: restated (verifier b108, log 15458): the post-hoc trigger was a length cut or an unmodified repository, and only 33 of the 41 tasks had ended on the cut
