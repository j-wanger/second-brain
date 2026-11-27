---
id: review-surface/2
theme: review-surface
question: What does a reviewer of agent work see first, and what is one step deeper?
principle: 'Present agent work for review in layers: the decision-relevant summary first and short, the full steps or trace one obvious step away.'
check: 'Open five review items in the product as a reviewer, and one item carrying a machine-made fix as both its author and a reviewer. Met: the first screen shows a short decision-relevant summary with the evidence decision 1 requires; the full steps or trace open in one visible action from that screen; steps that depend on each other appear together. Partial: layers exist but the trace takes more than one action or a separate tool, the first layer lacks the evidence, dependent steps are split, or only the full trace is shown with no summary. Gap: only a summary with no reachable trace. Noted, not scored: whether machine-made fixes reach reviewers only on request (one deployment).'
status: proposed
ideas:
- layer-review-content
- show-machine-fix-to-who-acts
loose:
- person-reviews-before-model-findings
- plans-open-top-down
audit: open
---
**Default:** Present agent work for review in layers: the decision-relevant summary first and short, the full steps or trace one obvious step away. The first layer carries the checkable evidence required by [decision: "What should a person see to make an informed review or approval?"], which takes precedence over brevity, since a summary is the agent's own account and can hide execution errors. The way to the deeper layer is visible on the first, and steps a reviewer must alternate between stay on one layer. A machine-made fix is shown to the party who will act on it, such as the author; reviewers reach it on request.
**Why:** In one web-agent study (n=12), step-level traces detailed enough to surface errors were overwhelmingly verbose while a high-level summary could hide execution errors, and progressive-disclosure guidance (unmeasured) adds that the split must be right, the way deeper obvious, and interdependent steps not split. The layered-versus-flat comparison is unmeasured: no study compared layered with flat review content. The fix-routing rule rests on one code-review deployment that hid machine fixes from reviewers because they felt bound to vet them.
**Changes when:** A reviewer-accuracy test on your surface ([decision: "How is a review surface tested?"]) shows reviewers accepting more wrong items with the trace one step away than with it shown in full: show it in full for that item type.

## Open
- Checker: The check cites 'the evidence decision 1 requires' as an informal reference. Cross-references must be [decision: "<question>"] with exact question text, here [decision: "What does a sign-off item or a
- Checker: The fix-routing rule (show a machine-made fix to the party who acts on it, reviewers on request) is routing by audience, not layering. It sits under the layering principle only loosely: for the author
- Checker: The first layer shows the agent's own summary, and one step deeper is the maker's full trace. Where the human reviewer is the checker, this conflicts with verification/2, which says the checker derive
- Checker: The why correctly says no study compared layered with flat review. The default's claim that the summary must be 'short' rests only on the n=12 remark ('overwhelmingly verbose') and unmeasured NN/g gui
- Conflict (review-surface/2 (and review-surface/1) vs verification/2): A person is the checker for an agent's change. Under review-surface/2 that person first sees the agent's own summary, with the maker's full trace one step away, and under review-surface/1 the agent's explanation may sit beside the output. verification/2 requires the checker to derive expectations from intent, not from the maker's code, trace or conclusions, and its GAP clause scores 'the checker gets only the maker's diff and the maker's explanation'. A review surface that complies with review-surface/2 therefore feeds the human checker the maker's conclusions first. One decision has to say whether a human reviewer counts as verification/2's checker and, if so, which layer comes first.
- Cross-reference note 2026-11-26: [decision: "Who checks the work, and what are they given?"] is now owner-approved in chat (sources/owner/2026-11-26-walkthrough-verification-2-checkers-and-context.md; not yet recorded in the Atlas). It no longer bars a human checker from the maker's summary or explanation: these may help explain or locate evidence while their conclusions stay claims to check, and expected behaviour comes from the requirements. The recorded conflict note is narrowed accordingly; which layer a reviewer sees first stays this pending decision's question, and nothing here is adopted.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
- 2026-11-24: corrected after independent review: check: fix routing (one deployment) noted, not scored; a trace with no summary is partial, not gap, since layering was never compared with flat content
- 2026-11-24: second correction after review check: the check scores the layering itself (summary first, trace one visible action away); only fix routing (one deployment) stays noted, not scored; Why says the layered-versus-flat comparison is unmeasured
- 2026-11-26: Open note: verification/2 now owner-approved; the review-surface conflict narrowed, nothing adopted; main text, check, frontmatter and audit unchanged.
- 2026-11-27: citation of review-surface/1 updated to its renamed question ("What should a person see to make an informed review or approval?"), citation only; no other change to the main text, check, frontmatter or audit.
