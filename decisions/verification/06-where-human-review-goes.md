---
id: verification/6
theme: verification
question: Where human review goes
status: proposed
ideas:
- approval-counts-as-oversight-only-when-tested
- keep-refactors-apart-from-fixes
- person-reviews-before-model-findings
- review-only-the-anomalies
- review-whole-change-after-slices
- show-machine-fix-to-who-acts
- small-diffs-for-review
---
**Default:** When tools make many similar changes cheap, code checks each change against the expected pattern and a person sees only the ones that differ [[review-only-the-anomalies]]. Keep each change small and single-purpose [[small-diffs-for-review]]. Count an approval as oversight only when it rested on an independent prior expectation and a real attempt to falsify [[approval-counts-as-oversight-only-when-tested]].
**Why:** Human attention is the binding cost; reviewers shown a stream of similar changes stop reading closely, and a collapsed lockfile diff let a large dependency change through unseen [[collapsed-lockfile-hid-lines]].
**Changes when:** Changes are not similar or not cheap: the anomaly filter no longer applies. A dangerous action, however routine, keeps its consent (agent boundaries owns consent).

## History
- 2026-11-23: extracted verbatim from themes/verification.md section 6; ideas placed by the principles dry run (review/principles/)
