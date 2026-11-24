---
id: verification/8
theme: verification
question: How is work sized and routed so review can see its defects?
principle: 'Shape agent work so a reviewer can see its defects: keep changes small and single-purpose, and of many cheap similar changes show a person only those code finds off-pattern.'
check: 'Sample 10 agent changes and one batch of similar changes (a codemod, dependency bumps, regenerated files). PASS: a written size limit (lines or files) that every sampled change meets; each change holds one kind of work (no refactor mixed with a fix or feature); sliced work has a recorded review of the combined diff before it ships; in the batch a script classifies each change as matching the expected pattern or not and the person''s queue shows only non-matching ones; any file hidden or collapsed in review is owned by a regenerate-and-compare check that fails on a hand edit. PARTIAL: a size limit exists but changes mix kinds of work, sliced work lacks a whole-change review, or a pattern check exists but the person still receives every change. GAP: no size limit and no single-purpose rule, or files are hidden or collapsed with no check owning them.'
status: proposed
ideas:
- small-diffs-for-review
- keep-refactors-apart-from-fixes
- review-whole-change-after-slices
- review-only-the-anomalies
loose:
- budget-risk-factors-per-task
from:
- verification/10
- verification/11
audit: passes
---
**Default:** Shape agent work so a reviewer can see its defects: keep changes small and single-purpose, and of many cheap similar changes show a person only those code finds off-pattern. Put refactors in their own change, plan the split before writing code, and review the assembled change as a whole after its slices pass; give a fix pass no code-quality target. Hide a file from reviewers only when a regenerate-and-compare check owns it, and show a machine-made fix only to whoever will act on it. Irreversible actions never go through the pattern filter; they keep consent under [decision: "Which actions still get a per-action gate?"].
**Why:** Review agents catch fewer bugs in larger diffs and in diffs mixing change types, and slices that each pass review do not make the assembled change clean. When similar changes are cheap, reviewer attention is the binding cost and reviewers stop reading closely: a collapsed lockfile diff let a large dependency change through unseen.
**Changes when:** None known yet

## Open
- Conflict (review-surface/3 vs verification/8): An agent's large change is planned as slices. verification/8 requires reviewing the assembled change as a whole after its slices pass, and sends a person only the off-pattern items from a batch of similar changes. review-surface/3 breaks up back-to-back runs of similar or closely spaced items. Slices of one change, or the off-pattern items from one codemod batch, are similar and closely spaced, so review-surface/3's interleaving scatters across a session the items verification/8 wants seen together. review-surface/3 should exempt items that belong to one change or batch, or say which decision wins.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
