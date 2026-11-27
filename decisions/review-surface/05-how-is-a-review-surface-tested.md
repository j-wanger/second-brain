---
id: review-surface/5
theme: review-surface
question: How is a review surface tested?
principle: Judge a review surface by reviewers' accuracy on items whose right verdict is known; speed, confidence and ratings can rise while accuracy does not.
check: 'Find the record for the last change to the review surface. Met: reviewers were scored with the changed surface on a labelled set holding both right and wrong items, dated after the change, with accuracy reported and acceptance of wrong items shown separately; any speed, confidence or rating figure sits beside accuracy and is not the stated reason to ship. Partial: a labelled-set accuracy score exists but predates the last surface change or pools right and wrong items. Gap: the surface was judged on speed, confidence, ratings or usage alone, or never tested.'
status: proposed
ideas:
- judge-review-surface-by-reviewer-accuracy
loose: []
audit: passes
---
**Default:** Judge a review surface by reviewers' accuracy on items whose right verdict is known; speed, confidence and ratings can rise while accuracy does not. Score reviewer and surface together on both right and wrong items, as any checker is scored under [decision: "How do you know a check can be trusted?"], reporting acceptance of wrong items on its own line. Speed, confidence and ratings may be reported beside accuracy, never as the reason to ship. Re-score after each change to the surface.
**Why:** A trace-review interface for web-agent runs let reviewers (n=12) find errors faster but did not meaningfully raise accuracy and raised confidence most when the answer was wrong, and in a crowd study (N=199) people rated least favourably the designs that cut overreliance most. Both samples are small or crowd-based and neither planted errors: the known verdicts came from task ground truth.
**Changes when:** None known yet

## Open
- Conflict (review-surface/5 vs evaluation/8): A team claims its new review surface improves oversight. review-surface/5 counts the claim as met when reviewers are scored on a labelled set of known right and wrong items, which is an offline test. evaluation/8 says oversight figures must come from sampled deployed sessions with model labels checked against human grades, 'not offline evals'. The same claim is met under one decision and a gap under the other. State that review-surface/5 governs accuracy on known verdicts while evaluation/8 governs oversight as observed in deployment, or let one take precedence.
- Cross-reference note 2026-11-26: [decision: "How do you know a check can be trusted?"] is now owner-approved in chat (sources/owner/2026-11-26-walkthrough-verification-9-check-reliability.md; not yet recorded in the Atlas). It counts both missed defects and wrongly rejected work against independent expectations, in proportion to the consequences; this decision's text, which scores reviewer and surface on right and wrong items and reports acceptance of wrong items on its own line, stays compatible and unchanged, and nothing of this pending decision is adopted there.
- Conflict resolution note 2026-11-27: evaluation/8 is now owner-approved in chat (sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md; not yet recorded in the Atlas) as "How do we know what the tool contributes in real use, including human oversight and effort?". It no longer rejects offline evidence: offline reviewer-accuracy tests on known verdicts and observations of oversight in deployment answer different questions and can complement each other, so the conflict above no longer arises from evaluation/8's side. This decision's policy, check and frontmatter are unchanged, and nothing of this pending decision is adopted there.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-26: Open note: verification/9 now owner-approved; compatible; main text, check, frontmatter and audit unchanged.
- 2026-11-27: Open note: the evaluation/8 conflict resolved by explanation after evaluation/8's approval; main text, check, frontmatter and audit unchanged.
