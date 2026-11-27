---
name: Choose the work mode by premise, code, checkability and recurrence
aliases: [whether and where to use an agent, mode ladder, delegate or assist]
kind: process
parent: null
theme: harness-engineering
io: {input: "a piece of work", operation: "ask in order whether the premise is right, whether code or an agent meets the need under the agreed code-or-model rule, whether the result can be checked at its cost level, whether it recurs", output: "a mode: do not do it, code, assist, delegate or standing loop"}
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: review-checks-correctness-not-need, type: borrows_from, why: "first question: the premise is checked before the work, since review of the work may not check it"}
  - {to: deterministic-baseline-first, type: borrows_from, why: "second question: where a simpler adequate code method meets the need, without an agent's needed capability or worthwhile benefit, the mode is code"}
  - {to: controls-follow-cost-level, type: borrows_from, why: "the checkability gate is judged at the work's cost level, and a level A action in a standing loop drops it one rung"}
  - {to: remeasure-checker-on-change, type: borrows_from, why: "a standing loop drops one rung when its checker re-measures worse"}
  - {to: "measure-tool-benefit-not-perceived", type: "borrows_from", why: "a mode is judged by relevant outcomes, experience included; perceived speed alone does not prove actual savings"}
  - {to: fan-out-only-for-separable-work, type: overlaps, why: "shared: an agent arrangement is used only where the work fits it; differs: that decides whether to split work across sub-agents, this whether and how far to hand work to an agent at all"}
---
Choose a work mode by asking in order: is the premise right, is code the better method, can the result be checked at its cost level, does it recur? Delegate only work so checkable, however capable the agent; otherwise assist.

## Implementations
- sources/owner/2026-11-19-choosing-the-work.md: owner decision setting the question order, checkability at the cost level as the gate on delegation, judging a mode by rework and escaped defects, no work reserved for the owner, and when a standing loop goes up or down (owner-signed policy)
- sources/web/cognition-com-blog-devin-annual-performance-review-2025.md: agent suits upfront-scoped, verifiable tasks (vendor, unmeasured)

## Notes
- Modes, lowest to highest: do not do it; code; assist (the person stays the author); delegate (end to end behind checks, the person reviews results); standing loop (no per-task review).
- A mode is judged by rework afterwards and escaped defects, not by time on the task or the person's own understanding.
- No work is reserved for the person when an agent could do it: delegate whatever passes the gates; learn by reading the results.
- Recurring work earns a standing loop when it has a measured checker and passes consistently over several runs. It drops one rung when the checker re-measures worse or an irreversible (level A) action appears in it. The number of runs is the owner's rule, not evidence.
- Decided (sources/owner/2026-11-19-production-loop.md): the person's learning channel is reading the knowledge store and its readings, separate from the work, so this policy need not protect the person's understanding.

## History
- 2026-11-19 b174: created from the owner's choosing-the-work decision record; the loop promotion and demotion rule kept in Notes, since it only refines when the top rung applies
- 2026-11-19 f-b174: overlaps relation to cost-beside-accuracy removed (the owner did not decide that running cost is part of choosing a mode)
- 2026-11-19 b175: open note on the person's understanding replaced by the owner's decision in the production-loop record: the knowledge store is the learning channel, so the work policy need not protect understanding
- 2026-11-24 b185: experienced-developers-kept-control-of-agents and staff-fully-delegated-a-small-share attached (evidence+); refined with Cognition's Devin annual review; statement unchanged
- 2026-11-26 harness-engineering closeout: statement replaced per the owner's walkthrough answer on harness-engineering/1 (sources/owner/2026-11-26-walkthrough-harness-engineering-1-code-and-model.md); reviewer-accepted wording (review/harness-engineering-closeout-reconciliation-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): io.operation; relation why (to deterministic-baseline-first)
- 2026-11-26 verification closeout: metadata aligned with the approved verification/1 (review/verification-1-metadata-2026-11-26.json): relation why (to review-checks-correctness-not-need)
- 2026-11-27 evaluation closeout: relation why (to measure-tool-benefit-not-perceived) revised per evaluation/8 (sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md; review/evaluation-8-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
