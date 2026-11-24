---
id: review-surface/3
theme: review-surface
question: How is a review queue ordered and sized for the reviewer working through it?
principle: Shape a human sign-off queue for the reviewer's state, watching time on task and runs of similar items or approvals, since verdicts drift with both.
check: 'Inspect the queue configuration and one week of review logs. Met: a session-length bound or enforced break exists; consecutive items of the same type or pattern are interleaved or spaced; a run of approvals above a stated length by one reviewer raises a second-look flag; reviewers rotate; each reviewer can see their approval trend beside defect data; no gated irreversible action was removed from the queue to cut its size. Partial: at least one of the session bound and the streak flag exists, but other items are missing. Gap: items are served in arrival order with no session bound and no streak handling, or gated irreversible actions were dropped to shorten the queue.'
status: proposed
ideas:
- shape-review-queue-for-reviewer-state
loose: []
audit: open
---
**Default:** Shape a human sign-off queue for the reviewer's state, watching time on task and runs of similar items or approvals, since verdicts drift with both. Bound session length and break up back-to-back runs of similar or closely spaced items. Flag a long run of one reviewer's approvals for a second look, rotate reviewers, and show each reviewer their approval trend beside defect data (recommended by the habituation study, untested). Which items reach the queue at all follows [decision: "How is work sized and routed so review can see its defects?"], and no gated irreversible action is dropped to shorten it ([decision: "Which actions still get a per-action gate?"]).
**Why:** In field data outside software (clinicians; asylum judges, loan officers, umpires) verdicts drifted with time on task and leaned against the previous decision most after streaks and for similar or close-in-time cases, and reviewers of agent pull requests approved more and commented less as they reviewed more (no defect measure, so agents improving is not excluded). No source tested a reshaped queue: the rules are inferred from where the drift was strongest.
**Changes when:** A comparison on your own queue shows the reshaping (session bound, interleaving, streak flags, rotation) leaving reviewer accuracy on known-verdict items unchanged ([decision: "How is a review surface tested?"]): drop the rules that cost throughput.

## Open
- Checker: The check is not exhaustive pass/fail. Take a queue that interleaves similar items but has no session bound and no streak flag: it fails Met, does not qualify for Partial (which needs the session boun
- Checker: The 'bound session length' rule rests only on the clinician time-on-task source (JAMA Intern Med), which the idea names in History and Notes but not in Implementations, and which the drafter did not r
- Checker: The principle's 'since verdicts drift with both' covers three listed factors (time on task, runs of similar items, runs of approvals). The NBER effect is that a verdict leans against the previous one,
- Checker: The streak-flag, rotation and approval-trend rules come from the habituation study's untested recommendations (rotate-and-audit-approval-streaks). The default says so ('untested'), which is acceptable
- Conflict (review-surface/3 vs verification/8): An agent's large change is planned as slices. verification/8 requires reviewing the assembled change as a whole after its slices pass, and sends a person only the off-pattern items from a batch of similar changes. review-surface/3 breaks up back-to-back runs of similar or closely spaced items. Slices of one change, or the off-pattern items from one codemod batch, are similar and closely spaced, so review-surface/3's interleaving scatters across a session the items verification/8 wants seen together. review-surface/3 should exempt items that belong to one change or batch, or say which decision wins.
- Conflict (review-surface/3 vs map/2): review-surface/3 flags a long run of one reviewer's approvals for a second look, which adds review items. map/2 keeps the gated set small because approvers who are asked often stop reading, and re-sizes the gated set of high-risk reversible actions when approval volume changes. On a busy queue the second-look flags raise approval volume. Under map/2 that could shrink the gated set of high-risk reversible actions, an effect neither decision intends. review-surface/3 should say that second looks do not count toward the approval volume map/2 sizes against, or cap them.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
